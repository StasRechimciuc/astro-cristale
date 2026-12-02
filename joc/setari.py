"""Constantele jocului: dimensiuni, fizică, culori, niveluri."""
from pathlib import Path

RADACINA = Path(__file__).resolve().parent.parent
IMAGINI = RADACINA / "assets" / "imagini"
SUNETE = RADACINA / "assets" / "sunete"
NIVELURI = RADACINA / "niveluri"
FISIER_REZULTATE = RADACINA / "rezultate" / "rezultate.json"

TITLU = "Astro Cristale"
FPS = 60
DALA = 54                      # 18 px în imagine x 3
COLOANE, RANDURI = 20, 12
BARA = 52                      # bara de sus (scor, vieți, timp)
LATIME = COLOANE * DALA
INALTIME = RANDURI * DALA + BARA
INALTIME_HARTA = RANDURI * DALA

# Fizica jucătorului (pixeli / cadru)
VITEZA = 5
GRAVITATIE = 0.7
SARITURA = -13.5
SARITURA_DUBLA = -12.0
ARC = -20.0
VITEZA_MAX_CADERE = 15
VIETI = 3
VIETI_MAX = 5
CADRE_INVULNERABIL = 90

# Punctaj
PUNCTE_CRISTAL = 10
PUNCTE_INIMA = 5
PUNCTE_SECUNDA = 2             # bonus pentru fiecare secundă rămasă

# Fiecare nivel: nume, timp (secunde), factor de viteză al inamicilor, tema grafică
DATE_NIVELURI = [
    {"fisier": "nivel1.txt", "nume": "Planeta Verde", "timp": 60, "viteza": 1.0,
     "iarba": 0, "fundal": 3},
    {"fisier": "nivel2.txt", "nume": "Planeta Deșert", "timp": 50, "viteza": 1.4,
     "iarba": 40, "fundal": 2},
    {"fisier": "nivel3.txt", "nume": "Planeta de Gheață", "timp": 45, "viteza": 1.8,
     "iarba": 80, "fundal": 1},
]

ALB = (255, 255, 255)
NEGRU = (20, 24, 38)
INCHIS = (38, 43, 68)
GALBEN = (254, 200, 70)
ROSU = (235, 80, 70)
VERDE = (60, 200, 130)
ALBASTRU = (45, 195, 250)
GRI = (160, 170, 190)
