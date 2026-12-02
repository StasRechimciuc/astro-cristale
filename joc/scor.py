"""Salvarea și citirea rezultatelor în fișierul JSON."""
import json
from datetime import datetime
from . import setari as s


def citeste(cale=s.FISIER_REZULTATE):
    try:
        date = json.loads(cale.read_text(encoding="utf-8"))
        return date if isinstance(date, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def salveaza(nume, scor, nivel, victorie, cale=s.FISIER_REZULTATE):
    """Adaugă un rezultat și păstrează lista sortată descrescător după scor."""
    rezultate = citeste(cale)
    rezultate.append({
        "nume": nume,
        "scor": scor,
        "nivel": nivel,
        "victorie": victorie,
        "data": datetime.now().strftime("%Y-%m-%d %H:%M"),
    })
    rezultate.sort(key=lambda r: r["scor"], reverse=True)
    cale.parent.mkdir(parents=True, exist_ok=True)
    cale.write_text(json.dumps(rezultate, ensure_ascii=False, indent=2), encoding="utf-8")
    return rezultate
