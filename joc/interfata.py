"""Ecranele jocului: bara de stare, meniu, mesaje, clasament."""
import pygame
from . import setari as s


def text(ecran, res, mesaj, marime, centru, culoare=s.ALB, umbra=True):
    f = res.font(marime)
    if umbra:
        u = f.render(mesaj, True, s.NEGRU)
        ecran.blit(u, u.get_rect(center=(centru[0] + 2, centru[1] + 3)))
    img = f.render(mesaj, True, culoare)
    ecran.blit(img, img.get_rect(center=centru))


def panou(ecran, latime, inaltime, opac=215):
    sup = pygame.Surface((latime, inaltime), pygame.SRCALPHA)
    pygame.draw.rect(sup, (*s.INCHIS, opac), sup.get_rect(), border_radius=18)
    pygame.draw.rect(sup, s.GALBEN, sup.get_rect(), 4, border_radius=18)
    r = sup.get_rect(center=(s.LATIME // 2, s.INALTIME // 2))
    ecran.blit(sup, r)
    return r


def bara(ecran, res, nivel, nr, scor):
    pygame.draw.rect(ecran, s.INCHIS, (0, 0, s.LATIME, s.BARA))
    y = s.BARA // 2
    for i in range(max(s.VIETI, nivel.jucator.vieti)):
        plin = i < nivel.jucator.vieti
        img = pygame.transform.scale(res.dale[44 if plin else 46], (44, 44))
        ecran.blit(img, (10 + i * 42, 4))
    text(ecran, res, f"Nivel {nr}: {nivel.date['nume']}", 32, (390, y))
    luate = nivel.total_cristale - len(nivel.cristale)
    ecran.blit(pygame.transform.scale(res.dale[67], (44, 44)), (580, 4))
    text(ecran, res, f"{luate}/{nivel.total_cristale}", 34, (655, y), s.ALBASTRU)
    text(ecran, res, f"Scor: {scor}", 34, (800, y), s.GALBEN)
    culoare = s.ROSU if nivel.secunde <= 10 else s.ALB
    text(ecran, res, f"Timp: {nivel.secunde}", 34, (970, y), culoare)


def meniu(ecran, res, fundal, ceas):
    ecran.blit(fundal, (0, s.BARA))
    pygame.draw.rect(ecran, s.INCHIS, (0, 0, s.LATIME, s.BARA))
    panou(ecran, 720, 480)
    cx = s.LATIME // 2
    text(ecran, res, "ASTRO CRISTALE", 92, (cx, 190), s.GALBEN)
    text(ecran, res, "Adună toate cristalele și ajungi la ușă înainte să expire timpul!", 28, (cx, 250))
    img = pygame.transform.scale(res.personaje[9 + (ceas // 20) % 2], (120, 120))
    ecran.blit(img, img.get_rect(center=(cx, 330)))
    text(ecran, res, "ENTER - Joacă", 40, (cx, 425), s.VERDE)
    sunet = "pornit" if res.sunet_activ else "oprit"
    text(ecran, res, f"C - Clasament      M - Sunet: {sunet}      ESC - Ieșire", 30, (cx, 475))
    text(ecran, res, "Săgeți / A D - mers    SPAȚIU - săritură (de două ori = dublă)", 26,
         (cx, 530), s.GRI)


def nume(ecran, res, fundal, valoare, ceas):
    ecran.blit(fundal, (0, s.BARA))
    panou(ecran, 620, 260)
    cx, cy = s.LATIME // 2, s.INALTIME // 2
    text(ecran, res, "Numele jucătorului:", 46, (cx, cy - 70))
    text(ecran, res, valoare + ("_" if (ceas // 25) % 2 else " "), 60, (cx, cy), s.GALBEN)
    text(ecran, res, "ENTER - Continuă      ESC - Înapoi", 28, (cx, cy + 80), s.GRI)


def mesaj(ecran, res, titlu, linii, culoare):
    r = panou(ecran, 680, 150 + 46 * len(linii))
    cx = s.LATIME // 2
    text(ecran, res, titlu, 74, (cx, r.top + 62), culoare)
    for i, linie in enumerate(linii):
        text(ecran, res, linie, 34, (cx, r.top + 130 + i * 46))


def clasament(ecran, res, fundal, rezultate):
    ecran.blit(fundal, (0, s.BARA))
    pygame.draw.rect(ecran, s.INCHIS, (0, 0, s.LATIME, s.BARA))
    r = panou(ecran, 860, 560)
    cx = s.LATIME // 2
    text(ecran, res, "CLASAMENT", 66, (cx, r.top + 55), s.GALBEN)
    if not rezultate:
        text(ecran, res, "Niciun rezultat încă.", 36, (cx, r.centery))
    coloane = (r.left + 60, r.left + 220, r.left + 400, r.left + 540, r.left + 720)
    for x, cap in zip(coloane, ("Loc", "Nume", "Scor", "Nivel", "Data")):
        text(ecran, res, cap, 28, (x, r.top + 110), s.ALBASTRU)
    for i, rez in enumerate(rezultate[:8]):
        y = r.top + 152 + i * 42
        culoare = s.VERDE if rez["victorie"] else s.ALB
        valori = (f"{i + 1}.", rez["nume"], rez["scor"], rez["nivel"], rez["data"])
        for x, v in zip(coloane, valori):
            text(ecran, res, str(v), 28, (x, y), culoare)
    text(ecran, res, "ESC - Înapoi", 28, (cx, r.bottom - 32), s.GRI)
