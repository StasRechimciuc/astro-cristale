"""Teste automate. Rulare din folderul proiectului: python -m unittest discover teste"""
import os
import sys
import tempfile
import unittest
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pygame                                   # noqa: E402
from joc import scor, setari as s               # noqa: E402
from joc.nivel import Nivel                     # noqa: E402
from joc.resurse import Resurse                 # noqa: E402


class TestJoc(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pygame.init()
        pygame.display.set_mode((s.LATIME, s.INALTIME))
        cls.res = Resurse()

    def nivel(self, i=0):
        return Nivel(self.res, s.DATE_NIVELURI[i])

    def test_hartile_sunt_complete(self):
        for i in range(len(s.DATE_NIVELURI)):
            n = self.nivel(i)
            self.assertIsNotNone(n.usa)
            self.assertGreater(n.total_cristale, 0)
            self.assertGreater(len(n.inamici), 0)

    def test_cristalul_da_puncte(self):
        n = self.nivel()
        n.jucator.rect.center = n.cristale.sprites()[0].rect.center
        n._coliziuni(n.jucator)
        self.assertEqual(n.puncte, s.PUNCTE_CRISTAL)

    def test_inamicul_ia_o_singura_viata(self):
        n = self.nivel()
        n.jucator.rect.center = n.inamici.sprites()[0].rect.center
        n._coliziuni(n.jucator)
        n._coliziuni(n.jucator)
        self.assertEqual(n.jucator.vieti, s.VIETI - 1)

    def test_pierde_fara_vieti(self):
        n = self.nivel()
        n.jucator.vieti = 0
        self.assertEqual(n.actualizeaza(0), "fara_vieti")

    def test_pierde_fara_timp(self):
        n = self.nivel()
        n.cadre_ramase = 1
        self.assertEqual(n.actualizeaza(0), "fara_timp")

    def test_usa_inchisa_pana_la_ultimul_cristal(self):
        n = self.nivel()
        n.jucator.rect.midbottom = n.usa.rect.midbottom
        self.assertIsNone(n.actualizeaza(0))
        n.cristale.empty()
        self.assertEqual(n.actualizeaza(0), "castigat")

    def test_dublu_salt(self):
        j = self.nivel().jucator
        j.pe_sol, j.sarituri = True, 0
        j.sari()
        j.sari()
        viteza = j.vy
        j.sari()                                # a treia este ignorată
        self.assertEqual(j.vy, viteza)

    def test_rezultate_json(self):
        with tempfile.TemporaryDirectory() as folder:
            cale = Path(folder) / "r.json"
            scor.salveaza("A", 10, 1, False, cale)
            scor.salveaza("B", 50, 3, True, cale)
            self.assertEqual([r["nume"] for r in scor.citeste(cale)], ["B", "A"])
            cale.write_text("stricat")
            self.assertEqual(scor.citeste(cale), [])


if __name__ == "__main__":
    unittest.main()
