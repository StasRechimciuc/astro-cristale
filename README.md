# Astro Cristale

**Autor:** Rechimciuc Stanislav, grupa DJ2401

Platformer 2D realizat în Python cu biblioteca **PyGame**.
Ești un astronaut: adună toate cristalele de pe fiecare planetă și ajungi la ușă înainte să expire timpul.

## Demo

[Demo_Astro_Cristale.mp4](Demo_Astro_Cristale.mp4), un minut de joc pe toate cele 3 planete

## Prezentare

[Prezentare_Astro_Cristale.pptx](Prezentare_Astro_Cristale.pptx)

## Darea de seamă

[Darea_de_seama_Astro_Cristale.pdf](Darea_de_seama_Astro_Cristale.pdf)

## Rulare

Necesită Python 3.9 sau mai nou.

```bash
pip install -r requirements.txt
python main.py
```

Pe macOS/Linux, dacă `pip`/`python` nu există, folosiți `pip3`/`python3`.

## Control

| Tastă | Acțiune |
|---|---|
| ← → sau A / D | mers |
| SPAȚIU, ↑ sau W | săritură (a doua oară în aer = săritură dublă) |
| P / ESC | pauză |
| ENTER | confirmare / nivelul următor |
| C | clasament (din meniu sau la final) |
| M | sunet pornit/oprit (din meniu) |

## Reguli

- 3 niveluri: Planeta Verde (60 s), Planeta Deșert (50 s), Planeta de Gheață (45 s). Inamicii devin tot mai rapizi.
- 3 vieți (maximum 5). Se pierde o viață la atingerea unui inamic, a țepilor sau la căderea în prăpastie.
- Cristal: 10 puncte. Inimă: 5 puncte și o viață. Fiecare secundă rămasă la final de nivel: 2 puncte.
- **Câștig:** terminarea celor 3 niveluri. **Pierdere:** 0 vieți sau timp expirat.

## Structura

```
main.py                  fișierul de bază
joc/
  setari.py              constante
  resurse.py             încărcare imagini și sunete
  jucator.py             clasa Jucator
  inamici.py             Inamic, Patrula, Zburator, Mina, Urmaritor
  nivel.py               harta, obiectele, coliziunile
  scor.py                citire/scriere JSON
  interfata.py           meniu, bara de stare, mesaje, clasament
  aplicatie.py           bucla principală și stările jocului
assets/imagini/          imagini
assets/sunete/           sunete
niveluri/                hărțile nivelurilor (text)
rezultate/rezultate.json rezultatele jocului
teste/                   teste automate
unelte/                  scriptul care generează sunetele
```

## Teste

```bash
python -m unittest discover teste
```

## Surse

- Grafică: [Pixel Platformer, Kenney](https://kenney.nl/assets/pixel-platformer), licență CC0
  (`assets/imagini/LICENTA_KENNEY.txt`).
- Sunete: generate cu `unelte/genereaza_sunete.py`.
