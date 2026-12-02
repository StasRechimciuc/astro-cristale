"""Încărcarea imaginilor (spritesheet) și a sunetelor."""
import pygame
from . import setari as s


def _taie(fisier, marime, scara=3):
    """Taie un spritesheet într-o listă de imagini, scalate fără blur."""
    foaie = pygame.image.load(str(s.IMAGINI / fisier)).convert_alpha()
    col, rand = foaie.get_width() // marime, foaie.get_height() // marime
    rezultat = []
    for y in range(rand):
        for x in range(col):
            img = foaie.subsurface((x * marime, y * marime, marime, marime))
            rezultat.append(pygame.transform.scale(img, (marime * scara, marime * scara)))
    return rezultat


class Resurse:
    """Ține toate resursele într-un singur loc, încărcate o singură dată."""

    def __init__(self):
        self.dale = _taie("dale.png", 18)
        self.personaje = _taie("personaje.png", 24)
        self.fundaluri = _taie("fundaluri.png", 24)
        self._fonturi = {}
        self.sunete = {}
        self.sunet_activ = True
        if pygame.mixer.get_init():
            for cale in s.SUNETE.glob("*.wav"):
                self.sunete[cale.stem] = pygame.mixer.Sound(str(cale))

    def font(self, marime):
        if marime not in self._fonturi:
            self._fonturi[marime] = pygame.font.Font(None, marime)
        return self._fonturi[marime]

    def reda(self, nume):
        if self.sunet_activ and nume in self.sunete:
            self.sunete[nume].play()

    def fundal(self, varianta):
        """Construiește fundalul unei planete. varianta: 1 gheață, 2 deșert, 3 verde."""
        sus, mijloc = {1: (0, (8, 9, 10, 11)), 2: (4, (12, 13)), 3: (6, (14, 15))}[varianta]
        jos = {1: 16, 2: 20, 3: 22}[varianta]
        sup = pygame.Surface((s.LATIME, s.INALTIME_HARTA))
        for rand in range(9):
            for col in range(15):
                if rand < 5:
                    idx = sus
                elif rand == 5:
                    idx = mijloc[col % len(mijloc)]
                else:
                    idx = jos
                sup.blit(self.fundaluri[idx], (col * 72, rand * 72))
        if varianta == 1:                           # noapte, ca astronautul să se vadă
            sup.fill((95, 125, 190), special_flags=pygame.BLEND_RGB_MULT)
        return sup
