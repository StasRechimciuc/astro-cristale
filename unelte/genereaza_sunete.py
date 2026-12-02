"""Generează efectele sonore ale jocului (fără fișiere externe)."""
import math
import random
import struct
import wave
from pathlib import Path

IESIRE = Path(__file__).resolve().parent.parent / "assets" / "sunete"
RATA = 44100


def ton(f1, f2, durata, volum=0.35, forma="patrat"):
    n = int(RATA * durata)
    faza, date = 0.0, []
    for i in range(n):
        p = i / n
        faza += (f1 + (f2 - f1) * p) / RATA
        if forma == "patrat":
            v = 1 if faza % 1 < 0.5 else -1
        elif forma == "zgomot":
            v = random.uniform(-1, 1)
        else:
            v = math.sin(2 * math.pi * faza)
        date.append(v * volum * (1 - p) * min(1, i / 200))
    return date


def note(frecvente, durata, **kw):
    return [v for f in frecvente for v in ton(f, f, durata, **kw)]


def scrie(nume, date):
    with wave.open(str(IESIRE / f"{nume}.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATA)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, v)) * 32767)) for v in date))


random.seed(1)
scrie("saritura", ton(280, 620, 0.15, 0.2))
scrie("arc", ton(200, 1100, 0.3, 0.25))
scrie("cristal", note([988, 1319], 0.09, forma="sinus"))
scrie("coliziune", [a + b for a, b in zip(ton(320, 80, 0.35, 0.25), ton(1, 1, 0.35, 0.25, "zgomot"))])
scrie("usa", note([523, 659, 784, 1047], 0.09, forma="sinus"))
scrie("start", note([392, 523], 0.14, forma="sinus"))
scrie("nivel", note([523, 659, 784, 659, 1047], 0.12, volum=0.22))
scrie("victorie", note([523, 523, 659, 784, 1047, 784, 1047, 1319], 0.16, volum=0.22))
scrie("esec", note([392, 349, 311, 262, 196], 0.22, volum=0.22))
