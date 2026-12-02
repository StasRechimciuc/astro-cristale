"""Bucla principală și stările jocului."""
import pygame
from . import interfata as ui
from . import scor, setari as s
from .nivel import Nivel
from .resurse import Resurse

SARIT = (pygame.K_SPACE, pygame.K_UP, pygame.K_w)
STANGA = (pygame.K_LEFT, pygame.K_a)
DREAPTA = (pygame.K_RIGHT, pygame.K_d)


class Joc:
    def __init__(self):
        pygame.mixer.pre_init(44100, -16, 1, 512)
        pygame.init()
        self.ecran = pygame.display.set_mode((s.LATIME, s.INALTIME))
        pygame.display.set_caption(s.TITLU)
        self.ceas_fps = pygame.time.Clock()
        self.res = Resurse()
        self.harta = pygame.Surface((s.LATIME, s.INALTIME_HARTA))
        self.fundal = self.res.fundal(3)
        self.ruleaza = True
        self.stare = "meniu"
        self.nume = ""
        self.ceas = 0
        self.taste = set()

    # ---------- controlul partidei ----------
    def porneste(self):
        self.indice, self.scor, self.vieti = 0, 0, s.VIETI
        self.incarca_nivel()

    def incarca_nivel(self):
        self.nivel = Nivel(self.res, s.DATE_NIVELURI[self.indice], self.vieti)
        self.stare, self.ceas = "intro", 0
        self.res.reda("start")

    def scor_curent(self):
        return self.scor + self.nivel.puncte

    def termina_nivel(self, rezultat):
        self.scor += self.nivel.puncte
        self.nivel.puncte = 0
        self.vieti = self.nivel.jucator.vieti
        if rezultat == "castigat" and self.indice + 1 < len(s.DATE_NIVELURI):
            self.stare = "nivel_gata"
            self.res.reda("nivel")
            return
        self.victorie = rezultat == "castigat"
        self.motiv = {"castigat": "Ai terminat toate cele 3 planete!",
                      "fara_vieti": "Ai rămas fără vieți.",
                      "fara_timp": "Timpul a expirat."}[rezultat]
        self.res.reda("victorie" if self.victorie else "esec")
        scor.salveaza(self.nume, self.scor, self.indice + 1, self.victorie)
        self.stare = "sfarsit"

    # ---------- evenimente ----------
    def apasare(self, ev):
        k = ev.key
        if self.stare == "meniu":
            if k == pygame.K_RETURN:
                self.stare = "nume"
            elif k == pygame.K_c:
                self.stare = "clasament"
            elif k == pygame.K_ESCAPE:
                self.ruleaza = False
            elif k == pygame.K_m:
                self.res.sunet_activ = not self.res.sunet_activ
        elif self.stare == "nume":
            if k == pygame.K_RETURN and self.nume.strip():
                self.nume = self.nume.strip()
                self.porneste()
            elif k == pygame.K_BACKSPACE:
                self.nume = self.nume[:-1]
            elif k == pygame.K_ESCAPE:
                self.stare = "meniu"
            elif ev.unicode.isprintable() and len(self.nume) < 12:
                self.nume += ev.unicode
        elif self.stare == "clasament":
            if k == pygame.K_ESCAPE:
                self.stare = "meniu"
        elif self.stare == "intro":
            if k == pygame.K_RETURN:
                self.stare = "joc"
        elif self.stare == "joc":
            if k in SARIT:
                self.nivel.jucator.sari()
            elif k in (pygame.K_p, pygame.K_ESCAPE):
                self.stare = "pauza"
        elif self.stare == "pauza":
            if k == pygame.K_p:
                self.stare = "joc"
            elif k == pygame.K_ESCAPE:
                self.stare = "meniu"
        elif self.stare == "nivel_gata":
            if k == pygame.K_RETURN:
                self.indice += 1
                self.incarca_nivel()
        elif self.stare == "sfarsit":
            if k == pygame.K_RETURN:
                self.porneste()
            elif k == pygame.K_c:
                self.stare = "clasament"
            elif k == pygame.K_ESCAPE:
                self.stare = "meniu"

    def evenimente(self):
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                self.ruleaza = False
            elif ev.type == pygame.KEYDOWN:
                self.taste.add(ev.key)
                self.apasare(ev)
            elif ev.type == pygame.KEYUP:
                self.taste.discard(ev.key)
            elif ev.type == pygame.WINDOWFOCUSLOST:
                self.taste.clear()

    # ---------- un cadru ----------
    def actualizeaza(self):
        self.ceas += 1
        if self.stare == "intro" and self.ceas > 150:
            self.stare = "joc"
        if self.stare == "joc":
            directie = int(any(k in self.taste for k in DREAPTA)) - \
                int(any(k in self.taste for k in STANGA))
            rezultat = self.nivel.actualizeaza(directie)
            if rezultat:
                self.termina_nivel(rezultat)

    def deseneaza(self):
        e, r = self.ecran, self.res
        if self.stare == "meniu":
            ui.meniu(e, r, self.fundal, self.ceas)
        elif self.stare == "nume":
            e.fill(s.INCHIS)
            ui.nume(e, r, self.fundal, self.nume, self.ceas)
        elif self.stare == "clasament":
            ui.clasament(e, r, self.fundal, scor.citeste())
        else:
            self.nivel.deseneaza(self.harta)
            e.blit(self.harta, (0, s.BARA))
            ui.bara(e, r, self.nivel, self.indice + 1, self.scor_curent())
            if self.stare == "intro":
                d = self.nivel.date
                ui.mesaj(e, r, f"NIVELUL {self.indice + 1}", [
                    d["nume"], f"Cristale: {self.nivel.total_cristale}    Timp: {d['timp']} secunde",
                    "Pregătește-te! (ENTER - start)"], s.GALBEN)
            elif self.stare == "pauza":
                ui.mesaj(e, r, "PAUZĂ", ["P - Continuă      ESC - Meniu"], s.ALBASTRU)
            elif self.stare == "nivel_gata":
                ui.mesaj(e, r, "NIVEL TERMINAT!", [f"Scor: {self.scor}", "ENTER - nivelul următor"], s.VERDE)
            elif self.stare == "sfarsit":
                ui.mesaj(e, r, "VICTORIE!" if self.victorie else "JOC TERMINAT", [
                    self.motiv, f"Scor final: {self.scor}",
                    "ENTER - din nou    C - clasament    ESC - meniu"],
                    s.VERDE if self.victorie else s.ROSU)

    def bucla(self):
        while self.ruleaza:
            self.evenimente()
            self.actualizeaza()
            self.deseneaza()
            pygame.display.flip()
            self.ceas_fps.tick(s.FPS)
        pygame.quit()
