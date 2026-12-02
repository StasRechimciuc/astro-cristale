"""Inamicii: fiecare clasă moștenește Inamic și are propriul comportament."""
import math
import pygame
from . import setari as s


class Inamic(pygame.sprite.Sprite):
    cadre_idx = (0,)
    hitbox = (36, 30)

    def __init__(self, resurse, celula, viteza):
        super().__init__()
        self.cadre = [resurse.personaje[i] for i in self.cadre_idx]
        col, rand = celula
        self.rect = pygame.Rect(0, 0, *self.hitbox)
        self.rect.midbottom = (col * s.DALA + s.DALA // 2, (rand + 1) * s.DALA)
        self.x, self.y = float(self.rect.x), float(self.rect.y)
        self.start_x, self.start_y = self.x, self.y
        self.viteza = viteza
        self.directie = 1
        self.t = 0

    def update(self, solide, jucator):
        self.t += 1
        self.comportament(solide, jucator)
        self.rect.topleft = (round(self.x), round(self.y))

    def comportament(self, solide, jucator):
        raise NotImplementedError

    def poate_merge(self, dx, solide):
        """Adevărat dacă în față nu e perete, margine de hartă sau prăpastie."""
        nou = pygame.Rect(round(self.x + dx), self.rect.y, *self.hitbox)
        if nou.left < 0 or nou.right > s.LATIME or nou.collidelist(solide) >= 0:
            return False
        picior = nou.right - 1 if dx > 0 else nou.left
        return any(r.collidepoint(picior, nou.bottom + 2) for r in solide)

    def deseneaza(self, ecran):
        img = self.cadre[(self.t // 8) % len(self.cadre)]
        if self.directie > 0:
            img = pygame.transform.flip(img, True, False)
        ecran.blit(img, img.get_rect(midbottom=self.rect.midbottom))


class Patrula(Inamic):
    """Merge pe platformă și se întoarce la margine."""
    cadre_idx = (15, 16)
    hitbox = (40, 36)

    def comportament(self, solide, jucator):
        dx = self.directie * 1.6 * self.viteza
        if self.poate_merge(dx, solide):
            self.x += dx
        else:
            self.directie *= -1


class Zburator(Inamic):
    """Zboară pe o traiectorie sinusoidală."""
    cadre_idx = (24, 25, 26, 25)
    hitbox = (40, 36)

    def comportament(self, solide, jucator):
        faza = self.t * 0.018 * self.viteza
        nou = self.start_x + math.sin(faza) * 200
        self.directie = 1 if nou >= self.x else -1
        self.x = nou
        self.y = self.start_y + math.sin(faza * 2.5) * 30


class Mina(Inamic):
    """Se mișcă pe verticală, sus-jos."""
    cadre_idx = (8,)
    hitbox = (44, 44)

    def comportament(self, solide, jucator):
        self.y = self.start_y + math.sin(self.t * 0.03 * self.viteza) * 90


class Urmaritor(Inamic):
    """Patrulează încet, dar aleargă spre jucător dacă acesta e aproape."""
    cadre_idx = (21, 22)
    hitbox = (54, 50)

    def comportament(self, solide, jucator):
        dist = jucator.rect.centerx - self.rect.centerx
        vazut = abs(dist) < 260 and abs(jucator.rect.centery - self.rect.centery) < 120
        dx = 1.0 * self.directie
        if vazut and abs(dist) > 6:
            self.directie = 1 if dist > 0 else -1
            dx = self.directie * 1.3 * self.viteza
        if self.poate_merge(dx, solide):
            self.x += dx
        elif not vazut:
            self.directie *= -1


TIPURI = {"W": Patrula, "F": Zburator, "X": Mina, "B": Urmaritor}
