"""Espacio: nombre, stack, proyectos (planetas), constelación, nave y Nicaragua desde órbita."""
import json
import math
import re
import sys
import textwrap
from base import *

sys.path[:0] = [str(REPO / ".github/scripts/constelacion"), str(REPO / ".github/scripts/mapa")]
import constelacion as con
import mapa as geo


def nombre():
    """El glitch de siempre, sobre el azul del banner y con el celeste y el oro de la portada."""
    s = (REPO / "assets/glitch-nombre.svg").read_text()
    s = s.replace('width="830" height="104" viewBox="0 0 830 104"', f'width="{W}" height="106" viewBox="0 0 830 104"')
    s = re.sub(r'<rect width="830" height="104" rx="10" fill="#0d1117"/>',
               f'<rect width="830" height="104" fill="{CIELO0}"/>' + estrellas("nombre", 6, 4, 824, 100, 40, evita=((205, 20, 625, 88),)), s)
    s = s.replace('<rect width="830" height="104" rx="10" fill="url(#b)"/>', '<rect width="830" height="104" fill="url(#b)" opacity=".5"/>')
    return s.replace('class="vino" fill="#d6406f"', f'class="vino" fill="{NARANJA}"')


def stack():
    iconos = (AQUI / "stack.svg").read_text().strip()
    ancho, alto = 441.75, 48
    iconos = iconos.replace("<svg ", f'<svg x="{(W - ancho) / 2}" y="14" ', 1)
    return svg(84, f'<rect width="{W}" height="84" fill="{CIELO0}"/>' + estrellas("stack", 4, 4, W - 4, 80, 30, evita=((195, 8, 650, 70),)) + iconos,
               titulo="Java, Kotlin, Python, Rust, TypeScript, PostgreSQL, Linux y Arch")


# ---------- proyectos ----------

ALTO_GRANDE, ALTO_CHICO = 330, 208
ALTO_PROY = ALTO_GRANDE + 2 * ALTO_CHICO


TEXTOS_PROY = [(30, 66, 425, 264)] + [(c * W // 2 + 152, ALTO_GRANDE + f * ALTO_CHICO + 40, c * W // 2 + 400, ALTO_GRANDE + f * ALTO_CHICO + 188) for f in (0, 1) for c in (0, 1)]


def fondo_proyectos():
    """Un solo cielo para las cinco imágenes: cada una es una ventana de este dibujo."""
    return (f'<rect width="{W}" height="{ALTO_PROY}" fill="url(#f)"/>'
            f'<ellipse cx="664" cy="230" rx="400" ry="220" fill="url(#neb1)"/>'
            f'<ellipse cx="180" cy="430" rx="380" ry="230" fill="url(#neb2)"/>'
            f'<ellipse cx="690" cy="590" rx="330" ry="150" fill="url(#neb3)"/>'
            + estrellas("proyectos", 4, 4, W - 4, ALTO_PROY - 4, 190, evita=TEXTOS_PROY))


DEFS_PROY = (vertical("f", CIELO0, CIELO1) + halo("neb1", "#c2521f", .30) + halo("neb2", "#1f7a8c", .28)
             + halo("neb3", "#6b3fb0", .28))


def esfera(id_, claro, medio, oscuro):
    return (f'<radialGradient id="{id_}" cx=".34" cy=".3" r=".8"><stop offset="0" stop-color="{claro}"/>'
            f'<stop offset=".45" stop-color="{medio}"/><stop offset="1" stop-color="{oscuro}"/></radialGradient>')


def etiqueta_lenguaje(x, y, lenguaje, nota=""):
    p = f'<circle cx="{x + 5}" cy="{y - 5}" r="5.5" fill="{color_de(lenguaje)}"/>' + T(x + 18, y, lenguaje, 13, color_de(lenguaje), True)
    return p + (T(x + 18 + len(lenguaje) * 7.8 + 16, y, nota, 13, TENUE) if nota else "")


def robosim():
    cx, cy, r = 664, 214, 100
    a, crateres = azar("crateres"), []
    for x, y, s in ((-44, -34, 15), (30, -62, 9), (48, -8, 18), (-10, 2, 10), (-70, 14, 8), (8, 42, 21), (-40, 58, 9)):
        crateres.append(f'<ellipse cx="{x}" cy="{y}" rx="{s}" ry="{s * .62:.1f}" fill="#8e2f1c" opacity=".55"/>'
                        f'<ellipse cx="{x + 1.5}" cy="{y + 2.5}" rx="{s * .84:.1f}" ry="{s * .46:.1f}" fill="#e9783a" opacity=".55"/>')
    # Robot de dos ruedas parado sobre el planeta, con bandana.
    robot = f'''<g transform="translate({cx - 14} {cy - r - 38})"><g class="robot">
<path d="M0,-44 v-17" stroke="#cfd8ea" stroke-width="3"/><circle cy="-64" r="5" fill="{ORO}" class="t0"/>
<rect x="-27" y="-46" width="54" height="36" rx="11" fill="#eaf1ff"/><rect x="-20" y="-37" width="40" height="19" rx="8" fill="#152043"/>
<circle cx="-9" cy="-28" r="4" fill="{CELESTE}"/><circle cx="9" cy="-28" r="4" fill="{CELESTE}"/>
<path d="M-27,-10 h54 l-9,9 h-36z" fill="{CORAL}"/><path d="M18,-6 l13,8 -11,2z" fill="{CORAL}"/>
<rect x="-22" y="0" width="44" height="26" rx="7" fill="{TURQUESA}"/><rect x="-8" y="7" width="16" height="11" rx="3" fill="#10635c"/>
<path d="M22,6 q16,-3 19,-20" stroke="#cfd8ea" stroke-width="5" fill="none" stroke-linecap="round" class="saluda"/>
<path d="M-22,6 q-14,4 -15,15" stroke="#cfd8ea" stroke-width="5" fill="none" stroke-linecap="round"/>
</g><g><circle cx="-18" cy="30" r="12" fill="#1b2444" stroke="#cfd8ea" stroke-width="4"/><circle cx="18" cy="30" r="12" fill="#1b2444" stroke="#cfd8ea" stroke-width="4"/></g></g>'''
    bloques = "".join(f'<g transform="translate({x} {y}) rotate({g})"><rect x="-{s}" y="-{s}" width="{2 * s}" height="{2 * s}" rx="4" fill="{c}" class="flota" style="animation-delay:-{i}s"/></g>'
                      for i, (x, y, s, g, c) in enumerate(((782, 96, 13, 18, ORO), (806, 168, 8, 40, CELESTE), (536, 118, 10, -20, VIOLETA), (742, 48, 7, 10, VERDE), (524, 232, 7, 30, CORAL))))
    cuerpo = (fondo_proyectos() + f'<circle cx="{cx}" cy="{cy}" r="{r + 14}" fill="url(#aura)"/>'
              f'<g clip-path="url(#pl)"><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#pg)"/><g transform="translate({cx} {cy})">{"".join(crateres)}</g>'
              f'<path d="M{cx + r * .55:.0f},{cy - r} A{r * 1.15:.0f},{r * 1.15:.0f} 0 0 1 {cx - r * .6:.0f},{cy + r} H{cx + r} V{cy - r}Z" fill="#3a0f2c" opacity=".30"/></g>'
              + bloques + robot
              + T(36, 98, "robosim-3d", 36, CREMA, True))
    for i, l in enumerate(textwrap.wrap("Simulador 3D para armar, programar y probar robots educativos sin tener el kit físico.", 42)):
        cuerpo += T(36, 138 + i * 24, l, 15.5, TEXTO)
    cuerpo += etiqueta_lenguaje(36, 232, "Rust")
    cuerpo += T(36, 258, "Hecho en equipo. Código privado.", 13, TENUE)
    return svg(ALTO_GRANDE, cuerpo, DEFS_PROY + esfera("pg", "#ffc06a", "#e8662f", "#6d1f2b") + halo("aura", NARANJA, .38)
               + f'<clipPath id="pl"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>',
               ".flota,.robot{animation:flota 5s ease-in-out infinite}.robot{animation-duration:3.2s}"
               "@keyframes sal{0%,60%,100%{transform:rotate(0)}70%,90%{transform:rotate(-16deg)}80%{transform:rotate(12deg)}}"
               ".saluda{transform-origin:22px 6px;animation:sal 4s ease-in-out infinite}", "robosim-3d: simulador 3D de robots")


def planeta_ascii(cx, cy, r):
    """Esfera de letras: la densidad sale de la luz y el color va del oro al turquesa."""
    p, paso = [], 9
    letras, n = " .:-=+*#%@", int(r // paso) + 1
    for f in range(-n, n + 1):
        for c in range(-n * 2, n * 2 + 1):
            x, y = c * 5.6, f * paso
            if x * x + y * y > r * r:
                continue
            z = math.sqrt(r * r - x * x - y * y)
            luz = max(0, (-x * .5 - y * .55 + z * .67) / r)
            i = min(9, int(2.4 + luz * 8))
            t = (y / r + 1) / 2
            col = mezcla(ORO, CORAL, t * 2) if t < .5 else mezcla(CORAL, VIOLETA, t * 2 - 1)
            p.append((round(y, 1), round(x, 1), letras[i], mezcla("#2a2c58", col, .5 + .5 * luz)))
    filas = {}
    for y, x, l, col in p:
        filas.setdefault(y, []).append((x, l, col))
    out = []
    for y, fila in filas.items():
        spans = "".join(f'<tspan x="{x}" fill="{col}">{l}</tspan>' for x, l, col in fila)
        out.append(f'<text y="{y + 2.6:.1f}" font-size="9.4" font-weight="700" text-anchor="middle">{spans}</text>')
    return f'<g transform="translate({cx} {cy})">' + "".join(out) + "</g>"


def planeta_mapa(cx, cy, r):
    """Globo con meridianos, un par de pines y un satélite que da vueltas."""
    g = "".join(f'<ellipse rx="{r * k:.1f}" ry="{r}" fill="none" stroke="#c9fff2" stroke-opacity=".35"/>' for k in (.34, .72))
    g += "".join(f'<ellipse cy="{r * s:.1f}" rx="{r * math.sqrt(1 - s * s):.1f}" ry="{r * .1:.1f}" fill="none" stroke="#c9fff2" stroke-opacity=".3"/>' for s in (-.55, 0, .55))
    pin = lambda x, y, c, k: (f'<g transform="translate({x} {y})"><circle r="4" fill="none" stroke="{c}" class="onda" style="animation-delay:-{k}s"/>'
                              f'<path d="M0,0 C-9,-11 -8,-21 0,-21 S9,-11 0,0Z" fill="{c}"/><circle cy="-14" r="3" fill="#0b2b38"/></g>')
    return (f'<g transform="translate({cx} {cy})"><circle r="{r}" fill="url(#pv)"/>{g}'
            f'{pin(-16, 6, ORO, 0)}{pin(18, -8, CORAL, 1)}{pin(8, 30, "#ffffff", 2)}'
            f'<g transform="rotate(-22)"><ellipse rx="{r * 1.42:.0f}" ry="{r * .4:.0f}" fill="none" stroke="{CELESTE}" stroke-opacity=".5" stroke-dasharray="2 5"/>'
            f'<circle r="4" fill="#fff"><animateMotion dur="9s" repeatCount="indefinite" path="M{-r * 1.42:.0f},0 a{r * 1.42:.0f},{r * .4:.0f} 0 1,0 {r * 2.84:.0f},0 a{r * 1.42:.0f},{r * .4:.0f} 0 1,0 {-r * 2.84:.0f},0"/></circle></g></g>')


def planeta_calendario(cx, cy, r):
    """Esfera cubierta por los días del mes; unos cuantos tienen entrega y brillan."""
    p, marcados = [], {4: ORO, 9: CORAL, 11: ORO, 17: CELESTE, 22: ORO, 26: VERDE}
    k = 0
    for f in range(6):
        for c in range(6):
            a1, a2 = (math.radians(-75 + f * 25 + d) for d in (2, 23))
            b1, b2 = (math.radians(-81 + c * 27 + d) for d in (2, 25))
            pt = lambda a, b: f"{r * .97 * math.cos(a) * math.sin(b):.1f},{r * .97 * math.sin(a):.1f}"
            col = marcados.get(k)
            p.append(f'<polygon points="{pt(a1, b1)} {pt(a1, b2)} {pt(a2, b2)} {pt(a2, b1)}" fill="{col or "#fffbe8"}" '
                     f'opacity="{1 if col else .16}"{f" class=\"t{k % 3}\"" if col else ""}/>')
            k += 1
    return (f'<g transform="translate({cx} {cy})"><circle r="{r}" fill="url(#pc)"/>{"".join(p)}'
            f'<g transform="translate({r * .95:.0f} {-r * .8:.0f})"><g class="flota"><circle r="13" fill="{CREMA}"/><path d="M-6,0 l4,5 8,-9" stroke="#1d7a5f" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></g></g>')


def planeta_anillos(cx, cy, r):
    """Planeta de bandas con anillos: Trackly."""
    bandas = "".join(f'<rect x="{-r}" y="{y}" width="{2 * r}" height="{h}" fill="{c}" opacity=".5"/>'
                     for y, h, c in ((-38, 9, "#ffe0a6"), (-20, 6, "#b23a5a"), (-6, 14, "#ffd08a"), (17, 7, "#a3304f"), (32, 10, "#ffb36b")))
    arco = lambda s, rx, ry, c, w: f'<path d="M{-rx},0 a{rx},{ry} 0 0,{s} {2 * rx},0" fill="none" stroke="{c}" stroke-width="{w}"/>'
    anillo = lambda s: arco(s, r * 1.5, r * .36, ORO, 5) + arco(s, r * 1.32, r * .29, "#ff9ab0", 3.5) + arco(s, r * 1.66, r * .42, "#fff3dc", 1.5)
    return (f'<g transform="translate({cx} {cy}) rotate(-16)">{anillo(1)}<circle r="{r}" fill="url(#pt)"/><g clip-path="url(#ct)">{bandas}</g>{anillo(0)}</g>')


CHICOS = [
    ("imagen-a-ascii", "imagen-a-ascii", "Convierte cualquier imagen en ASCII a color, desde la terminal o una página web.", "Python", "", lambda: planeta_ascii(78, 100, 55)),
    ("uamvirtual-calendario", "uamvirtual-calendario", "Pasa todo lo que publican tus profes en UAM Virtual a tu Google Calendar. Sin servidores.", "JavaScript", "", lambda: planeta_calendario(78, 100, 50)),
    ("trackly", "Trackly", "Finanzas, recordatorios y horario en una app de escritorio con JavaFX.", "Java", "Hecho en equipo", lambda: planeta_anillos(84, 100, 44)),
    ("visor-life360", "visor-life360", "Tu círculo de Life360 en un mapa, desde la compu y sin el teléfono.", "Python", "Código privado", lambda: planeta_mapa(78, 100, 48)),
]


def chico(i):
    _, titulo, desc, leng, nota, planeta = CHICOS[i]
    fila, col = divmod(i, 2)
    x0, y0 = col * W // 2, ALTO_GRANDE + fila * ALTO_CHICO
    g = planeta() + T(158, 58, titulo, 17, CREMA, True)
    lineas = textwrap.wrap(desc, 28)
    for k, l in enumerate(lineas):
        g += T(158, 86 + k * 20, l, 13.5, TEXTO)
    g += etiqueta_lenguaje(158, 86 + len(lineas) * 20 + 14, leng, nota)
    return svg(ALTO_CHICO, fondo_proyectos() + f'<g transform="translate({x0} {y0})">{g}</g>',
               DEFS_PROY + esfera("pv", "#a6ffe6", "#1fa38f", "#0c3a55") + esfera("pc", "#7fe0a8", "#2a8f6d", "#123a4a")
               + esfera("pt", "#ffd9a0", "#ee7d4a", "#64203f") + '<clipPath id="ct"><circle r="44"/></clipPath>',
               ".flota{animation:flota 4s ease-in-out infinite}@keyframes onda{from{r:3px;opacity:.9}to{r:15px;opacity:0}}.onda{animation:onda 3s ease-out infinite}",
               titulo, ancho=W // 2, caja=(x0, y0, W // 2, ALTO_CHICO))


# ---------- constelación ----------

# Centro de cada constelación, de la que tiene más repos a la que tiene menos.
SITIOS = [(230, 226), (668, 300), (622, 112), (500, 352), (752, 192), (452, 118), (560, 232)]

def constelacion(lista):
    alto = 420
    grupos = {}
    for r in lista:
        grupos.setdefault(r["lenguaje"], []).append(r)
    orden = sorted(grupos, key=lambda l: (-len(grupos[l]), l))[:len(SITIOS)]
    for l, s in zip(orden, SITIOS):
        con.colocar(grupos[l], s)
    visibles = [r for l in orden for r in grupos[l]]
    p = [f'<rect width="{W}" height="{alto}" fill="url(#f)"/>',
         # Vía láctea en diagonal.
         f'<g mask="url(#m)"><g transform="rotate(-24 423 210)"><ellipse cx="423" cy="230" rx="620" ry="105" fill="url(#via)"/><ellipse cx="560" cy="215" rx="300" ry="50" fill="url(#via2)"/></g></g>',
         estrellas("via", 4, 4, W - 4, alto - 4, 200)]
    for l in orden:
        for a, b in con.arbol(grupos[l]):
            p.append(f'<line x1="{a["x"]:.1f}" y1="{a["y"]:.1f}" x2="{b["x"]:.1f}" y2="{b["y"]:.1f}" stroke="{color_de(l)}" stroke-opacity=".55" stroke-width="1.2"/>')
    ocupado = [(r["x"] - 10, r["y"] - 10, r["x"] + 10, r["y"] + 10) for r in visibles]

    def libre(c):
        return c[0] >= 8 and c[2] <= W - 8 and c[1] >= 52 and c[3] <= alto - 8 and all(
            c[2] < o[0] or c[0] > o[2] or c[3] < o[1] or c[1] > o[3] for o in ocupado)

    textos = []
    for l in orden:
        n = len(grupos[l])
        ancho = max(len(l) * 9.6, 60)
        x = min(max(sum(r["x"] for r in grupos[l]) / n, ancho / 2 + 12), W - ancho / 2 - 12)
        abajo, arriba = max(r["y"] for r in grupos[l]), min(r["y"] for r in grupos[l])
        cand = [abajo + 34 + 8 * k for k in range(6)] + [arriba - 38 - 8 * k for k in range(6)]
        y = next((c for c in cand if libre((x - ancho / 2, c - 14, x + ancho / 2, c + 18))), min(cand[0], alto - 26))
        ocupado.append((x - ancho / 2, y - 14, x + ancho / 2, y + 18))
        textos.append(T(x, y, l, 16, color_de(l), True, "middle") + T(x, y + 16, f"{n} {'repo' if n == 1 else 'repos'}", 11.5, TENUE, ancla="middle"))
    top = sorted(visibles, key=lambda r: -r["commits"])[:7]
    for r in visibles:
        s, c = 6 + 2.5 * math.log2(r["commits"] + 1), color_de(r["lenguaje"])
        p.append(f'<circle cx="{r["x"]:.1f}" cy="{r["y"]:.1f}" r="{s * 1.9:.1f}" fill="url(#b{c[1:]})" opacity=".6"/>'
                 f'<path d="{con.estrella(r["x"], r["y"], s)}" fill="{mezcla(c, "#ffffff", .25)}"/><circle cx="{r["x"]:.1f}" cy="{r["y"]:.1f}" r="1.9" fill="#fff"/>')
        if r in top or r["lenguaje"] != "Java":
            w = len(r["nombre"]) * 6.9
            for dx, dy, an in ((s + 5, 4, "start"), (-s - 5, 4, "end"), (0, s + 15, "middle"), (0, -s - 7, "middle")):
                x0 = r["x"] + dx - (w if an == "end" else w / 2 if an == "middle" else 0)
                caja = (x0, r["y"] + dy - 11, x0 + w, r["y"] + dy + 3)
                if libre(caja):
                    ocupado.append(caja)
                    textos.append(T(r["x"] + dx, r["y"] + dy, r["nombre"], 11.5, "#d5daf0", ancla=an))
                    break
    fugaz = '<path d="M0,0 L-90,-34" stroke="url(#cola)" stroke-width="2" stroke-linecap="round" class="fugaz"/>'
    colores = {color_de(l) for l in orden}
    return svg(alto, "".join(p) + "".join(textos) + f'<g transform="translate(560 60)">{fugaz}</g>' + prompt("ls ~/repos --como-estrellas", ORO),
               vertical("f", CIELO1, CIELO2) + mascara(alto) + halo("via", "#7d6bd6", .34) + halo("via2", "#ff9ac0", .22)
               + '<linearGradient id="cola" x1="1" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
               + "".join(halo(f"b{c[1:]}", c) for c in sorted(colores)),
               "@keyframes fugaz{0%,88%{transform:translate(0,0);opacity:0}90%{opacity:1}100%{transform:translate(250px,95px);opacity:0}}.fugaz{animation:fugaz 9s linear infinite}",
               "Constelación de repos: cada repo público es una estrella y cada lenguaje tiene su color")


# ---------- nave ----------

NIVEL = {"FIRST_QUARTILE": "#4b62d6", "SECOND_QUARTILE": "#3fb4dc", "THIRD_QUARTILE": "#5fe0a8", "FOURTH_QUARTILE": "#ffd65c"}


def nave(cal):
    """Las contribuciones como enemigos: la nave barre las semanas y cada disparo limpia una columna."""
    alto, paso, lado = 296, 15, 11.5
    semanas = cal["weeks"][-53:]
    x0, y0 = (W - len(semanas) * paso) / 2, 72
    activas = [i for i, s in enumerate(semanas) if any(d["contributionCount"] for d in s["contributionDays"])]
    por, ini = .34, 1.2
    D = ini + len(activas) * por + 3.5
    f = lambda t: f"{t / D:.4f}"
    p = [f'<rect width="{W}" height="{alto}" fill="url(#f)"/>',
         f'<g mask="url(#m)"><g filter="url(#bl)"><path d="M-40,150 Q200,60 420,130 T846,90 V210 Q640,150 430,215 T0,235Z" fill="url(#aur)" class="aurora"/>',
         f'<path d="M0,190 Q240,120 470,185 T846,150 V240 Q620,205 420,250 T0,262Z" fill="url(#aur2)" class="aurora" style="animation-delay:-6s"/></g></g>',
         estrellas("nave", 4, 4, W - 4, alto - 4, 120), prompt("./nave --objetivo contribuciones", TURQUESA)]
    y_nave = 252
    xs, ts, balas = [W / 2], [0], []
    orden_t = {}
    for k, i in enumerate(activas):
        t = ini + k * por
        x = x0 + i * paso + lado / 2
        orden_t[i] = t
        xs += [x, x]; ts += [t - .06, t + .06]
        balas.append(f'<rect x="{x - 1.5:.1f}" y="{y_nave - 22}" width="3" height="15" rx="1.5" fill="#fff6c8" opacity="0">'
                     f'<animate attributeName="y" dur="{D:.2f}s" repeatCount="indefinite" values="{y_nave - 22};{y_nave - 22};{y0 - 12};{y0 - 12}" keyTimes="0;{f(t)};{f(t + .45)};1"/>'
                     f'<animate attributeName="opacity" dur="{D:.2f}s" repeatCount="indefinite" calcMode="discrete" values="0;1;0" keyTimes="0;{f(t)};{f(t + .45)}"/></rect>')
    xs += [xs[-1], W / 2]; ts += [D - 2, D]
    for i, s in enumerate(semanas):
        for d in s["contributionDays"]:
            x, y = x0 + i * paso, y0 + d["weekday"] * paso
            if not d["contributionCount"]:
                p.append(f'<rect x="{x:.1f}" y="{y}" width="{lado}" height="{lado}" rx="3" fill="#fff" opacity=".045"/>')
                continue
            muere = orden_t[i] + .45 * (y_nave - 22 - y) / (y_nave - 10 - y0)
            vuelve = D - 1.4 + 1.1 * i / len(semanas)
            p.append(f'<rect x="{x:.1f}" y="{y}" width="{lado}" height="{lado}" rx="3" fill="{NIVEL[d["contributionLevel"]]}">'
                     f'<animate attributeName="opacity" dur="{D:.2f}s" repeatCount="indefinite" calcMode="discrete" values="1;.06;1" keyTimes="0;{f(muere)};{f(vuelve)}"/></rect>')
    p += balas
    vals = ";".join(f"{x:.1f} {y_nave}" for x in xs)
    p.append(f'<g transform="translate({W / 2} {y_nave})"><animateTransform attributeName="transform" type="translate" dur="{D:.2f}s" repeatCount="indefinite" '
             f'values="{vals}" keyTimes="{";".join(f(t) for t in ts)}"/>'
             f'<path d="M-6,13 Q0,34 6,13Z" fill="{NARANJA}" class="llama"/><path d="M-3,13 Q0,24 3,13Z" fill="#fff6c8" class="llama"/>'
             f'<path d="M0,-20 L7,-2 L20,11 L7,9 L5,14 L-5,14 L-7,9 L-20,11 L-7,-2Z" fill="{CREMA}"/><path d="M0,-20 L7,-2 L7,9 L5,14 L0,14Z" fill="#c9b7e8"/>'
             f'<path d="M-20,11 l0,-9 M20,11 l0,-9" stroke="{CORAL}" stroke-width="3" stroke-linecap="round"/><ellipse cy="-3" rx="3" ry="6" fill="#2f8fc9"/></g>')
    p.append(T(W - 28, 40, f"{cal['totalContributions']:,} contribuciones en el último año", 13, TEXTO, ancla="end"))
    return svg(alto, "".join(p), vertical("f", CIELO2, CIELO3) + mascara(alto) + '<filter id="bl" x="-10%" y="-40%" width="120%" height="180%"><feGaussianBlur stdDeviation="17"/></filter>'
               + '<linearGradient id="aur" x1="0" x2="1"><stop offset="0" stop-color="#4fd0b5" stop-opacity="0"/><stop offset=".35" stop-color="#4fd0b5" stop-opacity=".42"/><stop offset=".7" stop-color="#7fd4e8" stop-opacity=".30"/><stop offset="1" stop-color="#b79bff" stop-opacity="0"/></linearGradient>'
               + '<linearGradient id="aur2" x1="0" x2="1"><stop offset="0" stop-color="#b79bff" stop-opacity="0"/><stop offset=".5" stop-color="#9bd45a" stop-opacity=".26"/><stop offset="1" stop-color="#4fd0b5" stop-opacity="0"/></linearGradient>',
               "@keyframes aurora{0%,100%{transform:translate(-20px,0) scaleY(1)}50%{transform:translate(20px,-8px) scaleY(1.12)}}.aurora{transform-origin:423px 170px;animation:aurora 12s ease-in-out infinite}"
               "@keyframes llama{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.6)}}.llama{transform-origin:0 13px;animation:llama .18s linear infinite}",
               "Contribuciones de uxvcharlie como juego de naves")


# ---------- Nicaragua desde órbita ----------

LAGOS = [[(-86.55, 12.50), (-86.25, 12.47), (-86.05, 12.32), (-86.13, 12.20), (-86.33, 12.17), (-86.47, 12.30)],
         [(-85.95, 12.02), (-85.62, 11.98), (-85.28, 11.68), (-84.85, 11.25), (-84.88, 11.08), (-85.25, 11.12), (-85.62, 11.32), (-85.85, 11.62)]]


def orbita():
    alto, cols, tam = 574, 60, 14
    poli = json.loads((REPO / ".github/scripts/mapa/nicaragua.json").read_text())
    LE, FI, mx, my = tam * .6, tam * 1.14, 30, 66
    O, E, S, N = geo.W, geo.E, geo.S, geo.N
    filas = round(cols * (N - S) / (E - O) * LE / FI)
    pos = lambda lon, lat: (mx + (lon - O) / (E - O) * cols * LE, my + (N - lat) / (N - S) * filas * FI)
    a, p = azar("tierra"), []
    celdas = {}
    for fi in range(filas):
        for c in range(cols):
            lon, lat = O + (c + .5) / cols * (E - O), N - (fi + .5) / filas * (N - S)
            if geo.dentro(poli, lon, lat):
                celdas[fi, c] = (lon, lat, any(geo.dentro(l, lon, lat) for l in LAGOS))
    for fi in range(filas):
        trozos, x = [], None
        for c in range(cols):
            if (fi, c) not in celdas:
                continue
            lon, lat, lago = celdas[fi, c]
            orilla = any((fi + i, c + j) not in celdas for i in (-1, 0, 1) for j in (-1, 0, 1))
            if lago:
                ch, col = "~", "#58c7f0"
            elif orilla:
                ch, col = "#", mezcla("#ffd65c", "#5fe0a8", (lon - O) / (E - O))
            else:  # Pacífico dorado y seco, Caribe verde y húmedo
                t = min(1, max(0, (lon + 87) / 2.6 + a.uniform(-.12, .12)))
                ch, col = a.choice(":+*:+"), mezcla("#c79a3c", "#2f9e62", t)
            trozos.append(f'<tspan x="{mx + c * LE:.1f}" fill="{col}">{ch}</tspan>')
        if trozos:
            p.append(f'<text y="{my + (fi + .8) * FI:.1f}" font-size="{tam}">{"".join(trozos)}</text>')
    for nom, lon, lat in geo.CIUDADES:
        x, y = pos(lon, lat)
        der = nom != "León"
        p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="url(#luz)"/><circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="#fff6c8"/>')
        w = len(nom) * 7.2
        p.append(f'<rect x="{x + (8 if der else -w - 14):.1f}" y="{y - 9:.1f}" width="{w + 6:.1f}" height="16" rx="4" fill="#1a1440" opacity=".78"/>'
                 + T(x + (11 if der else -11), y + 3.5, nom, 12, CREMA, ancla="" if der else "end"))
    x, y = pos(geo.MANAGUA[1], geo.MANAGUA[2])
    p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="30" fill="url(#luz)"/><circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="none" stroke="{ORO}" stroke-width="2" class="onda"/>'
             f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#fff"/>'
             f'<path d="M{x:.0f},{y + 7:.0f} V{y + 62:.0f} H{x - 34:.0f}" fill="none" stroke="{ORO}" stroke-width="1.4"/>'
             + T(x - 40, y + 67, "Managua", 16, ORO, True, "end"))
    dx = 578
    datos = [("Vivo en", "Managua, Nicaragua"), ("Estudio", "Ingeniería en Sistemas, UAM"), ("Hora", "UTC-6 todo el año"), ("Lagos", "Cocibolca y Xolotlán"), ("Volcanes", "Momotombo y Masaya")]
    for i, (k, v) in enumerate(datos):
        p.append(T(dx, 178 + i * 54, k, 12.5, VERDE, True) + T(dx, 197 + i * 54, v, 14, TEXTO))
    fondo = (f'<rect width="{W}" height="{alto}" fill="url(#f)"/><ellipse cx="280" cy="300" rx="420" ry="300" fill="url(#atm)" mask="url(#m)"/>' + estrellas("orbita", 4, 4, W - 4, alto - 4, 80, .5, ((0, 24, W, 48), (570, 160, W, 420), (24, 60, 540, 550))))
    return svg(alto, fondo + "".join(p) + prompt("locate managua", VERDE),
               vertical("f", CIELO3, CIELO4) + mascara(alto) + halo("atm", "#2f7fc0", .42) + halo("luz", "#ffd65c", .75),
               "@keyframes onda{from{r:5px;opacity:1}to{r:34px;opacity:0}}.onda{animation:onda 2.6s ease-out infinite}",
               "Mapa de Nicaragua en ASCII visto desde órbita, con Managua marcada")
