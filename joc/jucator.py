"""Jucătorul: un astronaut animat, controlat de utilizator."""
import pygame
from . import setari as s


class Jucator(pygame.sprite.Sprite):
    def __init__(self, resurse, pozitie):
        super().__init__()
        self.res = resurse
        self.cadre = [resurse.personaje[9], resurse.personaje[10]]
        self.start = pozitie
        self.rect = pygame.Rect(0, 0, 36, 46)      # hitbox, mai mic decât imaginea
        self.image = self.cadre[0]
        self.vieti = s.VIETI
        self.spre_dreapta = True
        self.ceas = 0
        self.reapare()

    def reapare(self):
        self.rect.midbottom = self.start
        self.vy = 0.0
        self.pe_sol = False
        self.sarituri = 0
        self.invulnerabil = 0
        self.mers = False

    def sari(self):
        """Săritură normală de pe sol sau a doua săritură în aer."""
        if self.pe_sol:
            self.vy, self.sarituri, self.pe_sol = s.SARITURA, 1, False
            self.res.reda("saritura")
        elif self.sarituri < 2:
            self.vy, self.sarituri = s.SARITURA_DUBLA, 2
            self.res.reda("saritura")

    def arunca(self):
        """Aruncat în sus de un arc."""
        self.vy, self.sarituri, self.pe_sol = s.ARC, 1, False
        self.res.reda("arc")

    def muta(self, directie, solide):
        """directie: -1 stânga, 0 pe loc, 1 dreapta. Coliziunile se rezolvă pe axe."""
        self.mers = directie != 0
        if directie:
            self.spre_dreapta = directie > 0
        self.rect.x += directie * s.VITEZA
        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(s.LATIME, self.rect.right)
        i = self.rect.collidelist(solide)
        if i >= 0:
            if directie > 0:
                self.rect.right = solide[i].left
            else:
                self.rect.left = solide[i].right

        self.vy = min(self.vy + s.GRAVITATIE, s.VITEZA_MAX_CADERE)
        self.rect.y += round(self.vy)
        self.pe_sol = False
        i = self.rect.collidelist(solide)
        if i >= 0:
            if self.vy > 0:
                self.rect.bottom = solide[i].top
                self.pe_sol, self.sarituri = True, 0
            else:
                self.rect.top = solide[i].bottom
            self.vy = 0.0
        if self.invulnerabil:
            self.invulnerabil -= 1

    def loveste(self):
        """Pierde o viață, dacă nu e în perioada de protecție."""
        if self.invulnerabil:
            return False
        self.vieti -= 1
        self.invulnerabil = s.CADRE_INVULNERABIL
        self.res.reda("coliziune")
        return True

    def deseneaza(self, ecran):
        self.ceas += 1
        if self.invulnerabil and (self.invulnerabil // 6) % 2:
            return                                  # clipește cât e protejat
        if not self.pe_sol:
            img = self.cadre[1]
        elif self.mers:
            img = self.cadre[(self.ceas // 7) % 2]
        else:
            img = self.cadre[0]
        if self.spre_dreapta:
            img = pygame.transform.flip(img, True, False)
        self.image = img
        ecran.blit(img, img.get_rect(midbottom=(self.rect.centerx, self.rect.bottom)))
