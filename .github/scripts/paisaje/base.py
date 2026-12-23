"""Piezas comunes del paisaje del perfil: paleta, fuente, textos, estrellas y armado del SVG."""
import base64
import hashlib
import random
from pathlib import Path
from xml.sax.saxutils import escape

AQUI = Path(__file__).resolve().parent
REPO = AQUI.parents[2]
FUENTES = REPO / ".github/scripts/fuentes"
W = 846  # ancho real de la columna del README en GitHub: así no hay medios píxeles entre escenas

# Colores donde se tocan las escenas. Cada una empieza donde termina la anterior.
CIELO0 = "#0b1220"   # fondo del banner de Mellon Collie
CIELO1 = "#12163a"   # fin de proyectos
CIELO2 = "#1f1a4d"   # fin de constelación
CIELO3 = "#2b1d5e"   # fin de la nave
CIELO4 = "#3d2068"   # fin del mapa
MAR0 = "#0f5c6e"     # fin del atardecer
MAR1 = "#0d4a63"     # fin del casete
MAR2 = "#0b3a57"     # fin de lenguajes
MAR3 = "#092a46"     # fin de visitantes
PAGINA = "#0d1117"   # GitHub oscuro

CREMA, TEXTO, TENUE = "#fff3dc", "#eef0f8", "#a9b1cc"
ORO, NARANJA, CORAL, VINO = "#ffd65c", "#ff9a4d", "#ff7d6b", "#d6547f"
CELESTE, TURQUESA, VERDE, VIOLETA = "#7fd4e8", "#4fd0b5", "#9bd45a", "#b79bff"

# Un color por lenguaje, el mismo en estrellas, peces, barras y proyectos.
LENGUAJE = {"Java": "#ff9a4d", "Python": "#5aa9ff", "Rust": "#ff7d6b", "Kotlin": "#b79bff",
            "JavaScript": "#ffd65c", "TypeScript": "#7fd4e8", "HTML": "#ff6fa3", "Swift": "#ffb38a",
            "CSS": "#9bd45a"}


def color_de(lenguaje):
    return LENGUAJE.get(lenguaje, TURQUESA)


def azar(texto):
    return random.Random(int(hashlib.sha256(texto.encode()).hexdigest()[:12], 16))


def mezcla(a, b, t):
    a, b = (tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in (a, b))
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def T(x, y, s, tam=14, color=TEXTO, negrita=False, ancla="", extra=""):
    b = ' font-weight="700"' if negrita else ""
    a = f' text-anchor="{ancla}"' if ancla else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{tam}" fill="{color}"{b}{a}{extra}>{escape(str(s))}</text>'


def prompt(orden, acento, x=28, y=40):
    return (f'<text x="{x}" y="{y}" font-size="14"><tspan fill="{acento}" font-weight="700">uxvcharlie@arch</tspan>'
            f'<tspan fill="{TENUE}">:~$ </tspan><tspan fill="{TEXTO}">{escape(orden)}</tspan></text>')


def vertical(id_, *paradas):
    """Degradado de arriba a abajo; cada parada es (posición, color) o solo color."""
    n = len(paradas)
    ps = [p if isinstance(p, tuple) else (i / (n - 1), p) for i, p in enumerate(paradas)]
    return (f'<linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1">'
            + "".join(f'<stop offset="{o:.3f}" stop-color="{c}"/>' for o, c in ps) + "</linearGradient>")


def mascara(alto, id_="m"):
    """Desvanece los brillos cerca del borde de arriba y de abajo, para que no se note la unión entre escenas."""
    return (f'<linearGradient id="{id_}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset=".2" stop-color="#fff"/>'
            f'<stop offset=".8" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>'
            f'<mask id="{id_}" maskUnits="userSpaceOnUse" x="-100" y="0" width="{W + 200}" height="{alto}"><rect x="-100" width="{W + 200}" height="{alto}" fill="url(#{id_}g)"/></mask>')


def halo(id_, color, op=0.9):
    return (f'<radialGradient id="{id_}"><stop offset="0" stop-color="{color}" stop-opacity="{op}"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')


def estrellas(clave, x0, y0, x1, y1, n, op=0.75, evita=((0, 24, W, 48),)):
    """Estrellas de fondo; ninguna cae en las cajas de `evita`, para que no parezcan tildes sobre el texto."""
    a, p = azar(clave), []
    for i in range(n):
        while True:
            x, y = a.uniform(x0, x1), a.uniform(y0, y1)
            if not any(c[0] <= x <= c[2] and c[1] <= y <= c[3] for c in evita):
                break
        c = a.choice(["#ffffff", "#ffffff", "#ffe9b0", "#bfe6ff", "#e3d2ff"])
        cl = f' class="t{i % 3}"' if i % 4 == 0 else ""
        p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{a.choice([.6, .8, 1, 1.4])}" '
                 f'fill="{c}" opacity="{a.uniform(.25, op):.2f}"{cl}/>')
    return "".join(p)


def _fuente(archivo, peso):
    d = base64.b64encode((FUENTES / archivo).read_bytes()).decode()
    return f"@font-face{{font-family:J;font-weight:{peso};src:url(data:font/woff2;base64,{d}) format('woff2')}}"


ESTILO = ("text{font-family:J,'JetBrains Mono',ui-monospace,monospace;white-space:pre}"
          "@keyframes t{0%,100%{opacity:.12}50%{opacity:.95}}"
          ".t0{animation:t 4s ease-in-out infinite}.t1{animation:t 6s ease-in-out -2s infinite}"
          ".t2{animation:t 5s ease-in-out -4s infinite}"
          "@keyframes flota{0%,100%{transform:translateY(-5px)}50%{transform:translateY(5px)}}"
          "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")


def svg(alto, cuerpo, defs="", css="", titulo="", ancho=W, caja=None):
    caja = caja or (0, 0, ancho, alto)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{ancho}" height="{alto}" '
            f'viewBox="{" ".join(str(c) for c in caja)}">\n'
            f'<!-- Fuente: JetBrains Mono, SIL Open Font License 1.1 -->\n<title>{escape(titulo)}</title>\n'
            f'<style>{_fuente("jbm-latin-Regular.woff2", 400)}{_fuente("jbm-latin-Bold.woff2", 700)}{ESTILO}{css}</style>\n'
            f'<defs>{defs}</defs>\n{cuerpo}\n</svg>\n')
