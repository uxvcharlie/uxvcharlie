"""Hora, clima y luna reales de Managua, y la paleta que les toca.

El clima y las horas de salida y puesta del sol vienen de Open-Meteo (gratis y sin clave). Si no responde,
el dibujo sale igual: cielo despejado, con la hora de verdad y un sol de 6:00 a 17:45.
"""
import json
import math
import urllib.request
from datetime import datetime, timedelta, timezone

from base import mezcla

MANAGUA = timezone(timedelta(hours=-6))
URL = ("https://api.open-meteo.com/v1/forecast?latitude=12.136&longitude=-86.251"
       "&current=temperature_2m,weather_code,cloud_cover&daily=sunrise,sunset&timezone=America%2FManagua&forecast_days=1")

# Una paleta por momento del día. El violeta de arriba y el turquesa de abajo no están: son fijos, para unir con las otras escenas.
CLAVES = ("c1 c2 c3 c4 c5 lejos v1 v2 v3 lado a1 a2 a3 a4 roca pasto nube reflejo").split()
PALETAS = {k: dict(zip(CLAVES, v.split())) for k, v in {
    "noche": "#1d1a52 #141b4a #16285c #24407a #3a5c92 #1c2a58 #232a5c #161b45 #0c1030 #6f8fd0 #35598c #1f3f72 #173a62 #14506a #0a0d26 #1d2450 #5a6aa8 #dfe9ff",
    "alba": "#4a2a7a #8a4a92 #e07a8e #ffb28a #ffd9a0 #a05a86 #6a3a72 #472659 #2a1845 #ffb28a #f0a890 #b0789c #5a6a9a #1f6c80 #2a1a40 #6a4a78 #ffc9b8 #ffe6bd",
    "dia": "#2f3f9c #2463b4 #58a9e2 #a6dcf2 #dff4ee #6fa3bd #5d8a62 #3f6b57 #2c5350 #d8f0a0 #8fd6e6 #4fb3d0 #2a90b0 #187488 #33454a #6f9a52 #ffffff #ffffff",
    "ocaso": "#5e2570 #97305f #e0573f #ff9a45 #ffc768 #a8405a #7a2a55 #4a1a45 #32123a #ff8a5c #f08a4b #b9566a #4b5a80 #1a6878 #241232 #57305a #ffb080 #ffe2a0",
    "crepusculo": "#3a2068 #4a2a78 #8a4080 #cf6a68 #f0a070 #5a3068 #40205a #2c1548 #1d0e36 #d0788a #c07070 #6a4a7c #34447a #185a72 #170c2a #3a2450 #a86a9e #ffd0b0",
}.items()}


def clima(ahora=None) -> dict:
    ahora = ahora or datetime.now(MANAGUA)
    d = {"ahora": ahora, "salida": ahora.replace(hour=6, minute=0), "puesta": ahora.replace(hour=17, minute=45), "temp": None, "codigo": 0, "nubes": 20}
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "perfil-readme"}), timeout=20) as r:
            x = json.load(r)
        en = lambda s: datetime.fromisoformat(s).replace(tzinfo=MANAGUA)
        d.update(salida=en(x["daily"]["sunrise"][0]), puesta=en(x["daily"]["sunset"][0]), temp=round(x["current"]["temperature_2m"]),
                 codigo=x["current"]["weather_code"], nubes=x["current"]["cloud_cover"])
    except (OSError, ValueError, KeyError, IndexError) as e:
        print(f"sin clima, sigo con la hora: {e}")
    return d


def estado(codigo: int, nubes: int) -> tuple:
    """(clase, texto) a partir del código WMO y del porcentaje de nubes."""
    if codigo >= 95:
        return "tormenta", "tormenta"
    if codigo in range(51, 68) or codigo in range(80, 83):
        return "lluvia", "llovizna" if codigo < 60 else "lluvia"
    if codigo in (45, 48):
        return "nublado", "neblina"
    if nubes >= 70:
        return "nublado", "nublado"
    return ("despejado", "algunas nubes") if nubes >= 35 else ("despejado", "despejado")


def _gris(color: str, k: float) -> str:
    r, g, b = (int(color[i:i + 2], 16) for i in (1, 3, 5))
    l = (.3 * r + .59 * g + .11 * b) * .82
    return mezcla(color, "#" + "".join(f"{min(255, round(v)):02x}" for v in (l * .94, l, l * 1.12)), k)


def paleta(d: dict) -> tuple:
    """(colores, noche): mezcla las dos paletas vecinas según los minutos al sol. `noche` va de 0 (día) a 1."""
    m = lambda t: t.hour * 60 + t.minute
    t, s, p = m(d["ahora"]), m(d["salida"]), m(d["puesta"])
    hitos = [(-1, "noche", 1), (s - 55, "noche", 1), (s + 5, "alba", .4), (s + 80, "dia", 0), (p - 75, "dia", 0),
             (p - 12, "ocaso", .15), (p + 28, "crepusculo", .6), (p + 70, "noche", 1), (1441, "noche", 1)]
    for (t0, a, n0), (t1, b, n1) in zip(hitos, hitos[1:]):
        if t0 <= t < t1:
            k = (t - t0) / (t1 - t0)
            col = {c: mezcla(PALETAS[a][c], PALETAS[b][c], k) for c in CLAVES}
            clase = estado(d["codigo"], d["nubes"])[0]
            g = {"despejado": 0, "nublado": .45, "lluvia": .62, "tormenta": .75}[clase]
            return {c: _gris(v, g) for c, v in col.items()}, n0 + (n1 - n0) * k
    raise ValueError(t)


def sol(d: dict):
    """Avance del sol por el cielo (0 al salir, 1 al ponerse) o None si es de noche. Deja margen para verlo tocar el agua."""
    x = (d["ahora"] - d["salida"]) / (d["puesta"] - d["salida"])
    return min(1, max(0, x)) if -.02 <= x <= 1.02 else None


def fase_lunar(ahora: datetime) -> float:
    """0 luna nueva, 0.25 cuarto creciente, 0.5 llena, 0.75 cuarto menguante."""
    return ((ahora - datetime(2000, 1, 6, 18, 14, tzinfo=timezone.utc)).total_seconds() / 86400 / 29.530588853) % 1


def luna(d: dict):
    """(avance por el cielo, fase) o None si no ha salido. La luna sale unos 50 minutos más tarde cada día."""
    f = fase_lunar(d["ahora"])
    x = ((d["ahora"] - d["salida"]) / timedelta(days=1) - f) % 1
    largo = (d["puesta"] - d["salida"]) / timedelta(days=1)
    return (x / largo, f) if x <= largo else None


def fiesta(d: dict) -> bool:
    """Fuegos artificiales en las noches del 24 y del 31 de diciembre, hasta el amanecer."""
    a = d["ahora"]
    anochecer, amanecer = d["puesta"] + timedelta(minutes=20), d["salida"] - timedelta(minutes=30)
    return ((a.month, a.day) in ((12, 24), (12, 31)) and a >= anochecer) or ((a.month, a.day) in ((12, 25), (1, 1)) and a <= amanecer)
