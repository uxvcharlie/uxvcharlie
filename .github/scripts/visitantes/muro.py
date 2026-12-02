"""Dibuja el muro de visitantes (SVG) a partir de firmas.json: las últimas firmas, cada una con
el avatar real de GitHub embebido en base64, el usuario y la fecha, en el estilo de las demás
tarjetas del README.

Solo usa la librería estándar.

Uso:
    python muro.py firmas.json -o visitantes.svg
"""

import argparse
import base64
import json
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from xml.sax.saxutils import escape

FUENTES = Path(__file__).parent.parent / "fuentes"

ANCHO = 830
MARGEN = 20
POR_FILA, MAX_FIRMAS = 5, 10
HUECO = 14
ANCHO_FICHA = (ANCHO - 2 * MARGEN - (POR_FILA - 1) * HUECO) / POR_FILA
RADIO = 46
TAM_AVATAR = RADIO * 2
ALTO_FICHA = 154

FONDO, GRIS, TEXTO, ROSA, CLAVE = "#0d1117", "#8b949e", "#c9d1d9", "#f0a8bc", "#d87492"
MESES = "ene feb mar abr may jun jul ago sep oct nov dic".split()
MANAGUA = timezone(timedelta(hours=-6))


def fuente(nombre: str, peso: int) -> str:
    datos = base64.b64encode((FUENTES / nombre).read_bytes()).decode()
    return (f"@font-face{{font-family:J;font-weight:{peso};"
            f"src:url(data:font/woff2;base64,{datos}) format('woff2')}}")


def fecha_corta(iso: str) -> str:
    f = datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(MANAGUA)
    return f"{f.day} {MESES[f.month - 1]}"


def _mime(cabecera: str | None, datos: bytes) -> str:
    tipo = (cabecera or "").split(";")[0].strip().lower()
    if tipo.startswith("image/"):
        return tipo
    if datos.startswith(b"\xff\xd8"):
        return "image/jpeg"
    if datos.startswith(b"RIFF") and datos[8:12] == b"WEBP":
        return "image/webp"
    if datos.startswith(b"GIF8"):
        return "image/gif"
    return "image/png"


def bajar_avatar(usuario: str) -> str | None:
    url = f"https://github.com/{usuario}.png?size=160"
    pedido = urllib.request.Request(url, headers={"User-Agent": "muro-visitantes"})
    try:
        with urllib.request.urlopen(pedido, timeout=15) as r:
            datos = r.read()
            mime = _mime(r.headers.get("Content-Type"), datos)
    except (urllib.error.URLError, TimeoutError, OSError):
        return None
    return f"data:{mime};base64,{base64.b64encode(datos).decode()}"


def ficha(idx: int, x: float, y: float, firma: dict) -> tuple[str, str]:
    piezas = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{ANCHO_FICHA:.1f}" height="{ALTO_FICHA:.1f}" '
              f'rx="8" fill="#11161d" stroke="#2a1620"/>']
    cx = x + ANCHO_FICHA / 2
    cy = y + 14 + RADIO
    data_uri = bajar_avatar(firma["usuario"])
    if data_uri:
        clip_def = f'<clipPath id="av{idx}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{RADIO}"/></clipPath>'
        piezas.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{RADIO}" fill="{FONDO}"/>')
        piezas.append(
            f'<image x="{cx - RADIO:.1f}" y="{cy - RADIO:.1f}" width="{TAM_AVATAR}" height="{TAM_AVATAR}" '
            f'href="{data_uri}" clip-path="url(#av{idx})" preserveAspectRatio="xMidYMid slice"/>'
        )
        piezas.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{RADIO}" fill="none" stroke="url(#borde)" stroke-width="2"/>')
    else:
        clip_def = ""
        inicial = escape(firma["usuario"][:1].upper() or "?")
        piezas.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{RADIO}" fill="#1c1218" stroke="url(#borde)" stroke-width="2"/>')
        piezas.append(f'<text x="{cx:.1f}" y="{cy + 11:.1f}" font-size="30" font-weight="700" '
                      f'text-anchor="middle" fill="{ROSA}">{inicial}</text>')

    usuario = firma["usuario"] if len(firma["usuario"]) <= 15 else firma["usuario"][:14] + "…"
    piezas.append(f'<text class="u" x="{cx:.1f}" y="{y + ALTO_FICHA - 26:.1f}" text-anchor="middle">'
                  f'<tspan fill="{GRIS}">@</tspan><tspan fill="{ROSA}">{escape(usuario)}</tspan></text>')
    piezas.append(f'<text class="f" x="{cx:.1f}" y="{y + ALTO_FICHA - 11:.1f}" text-anchor="middle" '
                  f'fill="{GRIS}">{fecha_corta(firma["fecha"])}</text>')
    return clip_def, "".join(piezas)


def construir(firmas: list) -> str:
    recientes = sorted(firmas, key=lambda f: f["fecha"], reverse=True)[:MAX_FIRMAS]
    piezas = []
    clips = []
    y = MARGEN

    # Cabecera: el comando y el total
    piezas.append(f'<text class="c" x="{MARGEN}" y="{y + 12}"><tspan fill="{ROSA}" font-weight="700">~ </tspan>'
                  f'<tspan fill="{GRIS}">$ </tspan><tspan fill="{TEXTO}">tail -n {MAX_FIRMAS} visitantes.log</tspan></text>')
    total = f"{len(firmas)} {'firma' if len(firmas) == 1 else 'firmas'}"
    piezas.append(f'<text class="c" x="{ANCHO - MARGEN}" y="{y + 12}" text-anchor="end" fill="{GRIS}">{total}</text>')
    y += 30

    if recientes:
        for i, firma in enumerate(recientes):
            fila, col = divmod(i, POR_FILA)
            clip_def, cuerpo = ficha(i, MARGEN + col * (ANCHO_FICHA + HUECO), y + fila * (ALTO_FICHA + HUECO), firma)
            if clip_def:
                clips.append(clip_def)
            piezas.append(cuerpo)
        filas = (len(recientes) + POR_FILA - 1) // POR_FILA
        y += filas * ALTO_FICHA + (filas - 1) * HUECO
    else:
        alto_vacio = 70
        piezas.append(f'<rect x="{MARGEN}" y="{y}" width="{ANCHO - 2 * MARGEN}" height="{alto_vacio}" rx="8" '
                      f'fill="none" stroke="#4a1c2d" stroke-dasharray="4 4"/>')
        piezas.append(f'<text class="c" x="{ANCHO / 2}" y="{y + alto_vacio / 2 + 4}" text-anchor="middle" '
                      f'fill="{GRIS}">visitantes.log está vacío</text>')
        y += alto_vacio

    # Pie: cómo firmar
    y += 26
    piezas.append(f'<text class="c" x="{MARGEN}" y="{y}"><tspan fill="{CLAVE}" font-weight="700">→ </tspan>'
                  f'<tspan fill="{TEXTO}">tocá el muro para dejar tu firma</tspan>'
                  f'<tspan fill="{GRIS}"> (un issue que dice "firmar")</tspan></text>')
    alto = round(y + MARGEN)

    estilo = (
        fuente("jbm-latin-Regular.woff2", 400) + fuente("jbm-latin-Bold.woff2", 700) +
        "text{font-family:J,'JetBrains Mono',ui-monospace,monospace;white-space:pre}"
        ".u{font-size:11px}.f{font-size:10px}.c{font-size:13px}"
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{ANCHO}" height="{alto}" viewBox="0 0 {ANCHO} {alto}">\n'
        f'<!-- Fuente: JetBrains Mono, SIL Open Font License 1.1 -->\n'
        f'<title>Muro de visitantes: {total}</title>\n'
        f'<style>{estilo}</style>\n'
        f'<defs><linearGradient id="borde" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="#b0566f"/><stop offset="1" stop-color="#4f3852"/></linearGradient>'
        f'{"".join(clips)}</defs>\n'
        f'<rect x="1" y="1" width="{ANCHO - 2}" height="{alto - 2}" rx="10" fill="{FONDO}" '
        f'stroke="url(#borde)" stroke-width="2"/>\n'
        + "\n".join(piezas) + "\n</svg>\n"
    )


def main():
    p = argparse.ArgumentParser()
    p.add_argument("firmas")
    p.add_argument("-o", "--salida", default="visitantes.svg")
    a = p.parse_args()
    ruta = Path(a.firmas)
    firmas = json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else []
    Path(a.salida).write_text(construir(firmas), encoding="utf-8")
    print(f"{a.salida}: {len(firmas)} {'firma' if len(firmas) == 1 else 'firmas'}")


if __name__ == "__main__":
    main()
