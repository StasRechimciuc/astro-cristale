"""Un nivel: citește harta din fișier, ține sprite-urile și verifică coliziunile."""
import math
import pygame
from . import setari as s
from .inamici import TIPURI
from .jucator import Jucator


class Obiect(pygame.sprite.Sprite):
    """Cristal, inimă, țepi, arc sau ușă."""

    def __init__(self, imagini, celula, hitbox=None):
        super().__init__()
        self.imagini = imagini
        self.image = imagini[0]
        col, rand = celula
        self.cadru = pygame.Rect(col * s.DALA, rand * s.DALA, s.DALA, s.DALA)
        self.rect = self.cadru.copy()
        if hitbox:
            self.rect = pygame.Rect(0, 0, *hitbox)
            self.rect.midbottom = self.cadru.midbottom

    def deseneaza(self, ecran, dy=0):
        ecran.blit(self.image, self.cadru.move(0, dy))


class Nivel:
    def __init__(self, resurse, date, vieti=s.VIETI):
        self.res = resurse
        self.date = date
        self.solide = []
        self.inamici = pygame.sprite.Group()
        self.cristale = pygame.sprite.Group()
        self.inimi = pygame.sprite.Group()
        self.tepi = pygame.sprite.Group()
        self.arcuri = pygame.sprite.Group()
        self.usa = None
        self.puncte = 0
        self.cadre_ramase = date["timp"] * s.FPS
        self.ceas = 0
        self.fundal = resurse.fundal(date["fundal"])
        randuri = (s.NIVELURI / date["fisier"]).read_text(encoding="utf-8").split()
        self._construieste(randuri)
        self.jucator.vieti = vieti
        self.total_cristale = len(self.cristale)

    # ---------- construirea hărții ----------
    def _construieste(self, randuri):
        d = self.res.dale
        for r, rand in enumerate(randuri):
            for c, simbol in enumerate(rand):
                celula = (c, r)
                if simbol == "#":
                    rect = pygame.Rect(c * s.DALA, r * s.DALA, s.DALA, s.DALA)
                    self.solide.append(rect)
                    self.fundal.blit(d[self._alege_dala(randuri, r, c)], rect)
                elif simbol == "P":
                    poz = (c * s.DALA + s.DALA // 2, (r + 1) * s.DALA)
                    self.jucator = Jucator(self.res, poz)
                elif simbol == "C":
                    self.cristale.add(Obiect([d[67]], celula))
                elif simbol == "H":
                    self.inimi.add(Obiect([d[44]], celula))
                elif simbol == "S":
                    self.tepi.add(Obiect([d[68]], celula, (40, 22)))
                elif simbol == "J":
                    self.arcuri.add(Obiect([d[107], d[108]], celula, (48, 26)))
                elif simbol == "D":
                    self.usa = Obiect([d[150], d[130]], celula, (40, 54))
                elif simbol in TIPURI:
                    self.inamici.add(TIPURI[simbol](self.res, celula, self.date["viteza"]))

    def _alege_dala(self, randuri, r, c):
        """Alege marginea potrivită: stânga, mijloc, dreapta sau singură."""
        def solid(rr, cc):
            if cc < 0 or cc >= s.COLOANE or rr >= s.RANDURI:
                return True
            return rr >= 0 and randuri[rr][cc] == "#"
        st, dr = solid(r, c - 1), solid(r, c + 1)
        pozitie = 2 if st and dr else 3 if st else 1 if dr else 0
        baza = self.date["iarba"] + (20 if solid(r + 1, c) else 0)
        return baza + pozitie

    # ---------- logica ----------
    @property
    def usa_deschisa(self):
        return not self.cristale

    @property
    def secunde(self):
        return max(0, math.ceil(self.cadre_ramase / s.FPS))

    def actualizeaza(self, directie):
        """Un cadru de joc. Întoarce None, 'castigat', 'fara_vieti' sau 'fara_timp'."""
        self.ceas += 1
        self.cadre_ramase -= 1
        j = self.jucator
        j.muta(directie, self.solide)
        self.inamici.update(self.solide, j)
        self._coliziuni(j)
        if j.vieti <= 0:
            return "fara_vieti"
        if self.cadre_ramase <= 0:
            return "fara_timp"
        if self.usa_deschisa and j.rect.colliderect(self.usa.rect):
            self.puncte += self.secunde * s.PUNCTE_SECUNDA
            return "castigat"
        return None

    def _coliziuni(self, j):
        if pygame.sprite.spritecollide(j, self.cristale, True):
            self.puncte += s.PUNCTE_CRISTAL
            self.res.reda("usa" if self.usa_deschisa else "cristal")
        if pygame.sprite.spritecollide(j, self.inimi, True):
            self.puncte += s.PUNCTE_INIMA
            j.vieti = min(s.VIETI_MAX, j.vieti + 1)
            self.res.reda("cristal")
        for arc in self.arcuri:
            atins = j.rect.colliderect(arc.rect) and j.vy >= 0
            arc.image = arc.imagini[1 if atins else 0]
            if atins:
                j.arunca()
        if pygame.sprite.spritecollideany(j, self.inamici) or \
                pygame.sprite.spritecollideany(j, self.tepi):
            j.loveste()
        if j.rect.top > s.INALTIME_HARTA:           # a căzut în prăpastie
            j.vieti -= 1
            self.res.reda("coliziune")
            j.reapare()
            j.invulnerabil = s.CADRE_INVULNERABIL

    # ---------- desenare ----------
    def deseneaza(self, ecran):
        ecran.blit(self.fundal, (0, 0))
        self.usa.image = self.usa.imagini[1 if self.usa_deschisa else 0]
        self.usa.deseneaza(ecran)
        if self.usa_deschisa and (self.ceas // 15) % 2:
            pygame.draw.rect(ecran, s.GALBEN, self.usa.cadru.inflate(8, 8), 4, border_radius=8)
        for grup in (self.tepi, self.arcuri, self.inimi):
            for ob in grup:
                ob.deseneaza(ecran)
        for i, ob in enumerate(self.cristale):
            ob.deseneaza(ecran, round(math.sin(self.ceas * 0.08 + i) * 5))
        for inamic in self.inamici:
            inamic.deseneaza(ecran)
        self.jucator.deseneaza(ecran)
