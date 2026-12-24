"""El mar: visitantes y acuario."""
import math
import sys
from base import *

sys.path.insert(0, str(REPO / ".github/scripts/visitantes"))
import muro


# ---------- bajo el agua ----------

def burbujas(clave, n, alto):
    a = azar(clave)
    return "".join(f'<circle cx="{a.uniform(10, W - 10):.0f}" cy="{alto + 6}" r="{a.uniform(1.6, 5):.1f}" fill="#d8fbff" fill-opacity=".10" stroke="#d8fbff" stroke-opacity=".55" '
                   f'class="bur" style="animation-duration:{a.uniform(7, 14):.1f}s;animation-delay:-{a.uniform(0, 14):.1f}s"/>' for _ in range(n))


def css_burbujas(alto):
    return f"@keyframes bur{{0%{{transform:translate(0,0)}}50%{{transform:translate(9px,-{alto / 2:.0f}px)}}88%{{opacity:1}}100%{{transform:translate(0,-{alto + 14}px);opacity:0}}}}.bur{{animation:bur linear infinite}}"


def visitantes(firmas):
    alto, r = 250, 50
    rec = sorted(firmas, key=lambda f: f["fecha"], reverse=True)[:5]
    p, defs = [f'<rect width="{W}" height="{alto}" fill="url(#f)"/>', burbujas("vis", 18, alto), titulo("Visitantes"),
               T(W - 28, 40, f"{len(firmas)} {'firma' if len(firmas) == 1 else 'firmas'}", 13, TEXTO, ancla="end")], ""
    for i in range(5):
        x, y = 103 + i * 160, 122 + (8 if i % 2 else -4)
        g = ""
        if i < len(rec):
            f = rec[i]
            defs += f'<clipPath id="a{i}"><circle r="{r - 5}"/></clipPath>'
            img = f.get("avatar")
            g += (f'<image x="{5 - r}" y="{5 - r}" width="{2 * r - 10}" height="{2 * r - 10}" href="{img}" clip-path="url(#a{i})" preserveAspectRatio="xMidYMid slice"/>' if img
                  else T(0, 12, f["usuario"][:1].upper(), 34, CREMA, True, "middle"))
            nom = f["usuario"] if len(f["usuario"]) < 17 else f["usuario"][:16] + "…"
            pie = T(0, r + 24, nom, 13, CREMA, True, "middle") + T(0, r + 41, muro.fecha_corta(f["fecha"]), 11.5, TENUE, ancla="middle")
        else:
            g += f'<path d="M-11,0 h22 M0,-11 v22" stroke="#d8fbff" stroke-width="3" stroke-linecap="round" opacity=".75"/>' if i == len(rec) else ""
            pie = T(0, r + 24, "Dejá tu firma", 13, ORO, True, "middle") if i == len(rec) else ""
        p.append(f'<g transform="translate({x} {y})"><g class="b" style="animation-delay:-{i * 1.3}s">{g}<circle r="{r}" fill="url(#bur)" stroke="#c9f6ff" stroke-opacity="{.8 if i <= len(rec) else .3}" stroke-width="1.6"/>'
                 f'<path d="M{-r * .68:.0f},{-r * .3:.0f} A{r * .74:.0f},{r * .74:.0f} 0 0 1 {-r * .2:.0f},{-r * .7:.0f}" stroke="#fff" stroke-opacity=".7" stroke-width="4" fill="none" stroke-linecap="round"/>{pie}</g></g>')
    return svg(alto, "".join(p), vertical("f", MAR1, MAR3) + defs
               + '<radialGradient id="bur" cx=".5" cy=".5" r=".5"><stop offset=".7" stop-color="#9beaff" stop-opacity="0"/><stop offset="1" stop-color="#9beaff" stop-opacity=".34"/></radialGradient>',
               css_burbujas(alto) + ".b{animation:flota 5s ease-in-out infinite}", "Muro de visitantes: tocá para dejar tu firma")


# ---------- acuario ----------

OSC = "#10182e"


def ojo(x, y, s, dormido):
    if dormido:
        return f'<path d="M{x - s:.1f},{y:.1f} q{s:.1f},{s:.1f} {2 * s:.1f},0" stroke="{OSC}" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s * 1.25:.1f}" fill="#fff"/><circle cx="{x + s * .25:.1f}" cy="{y:.1f}" r="{s * .75:.1f}" fill="{OSC}"/>'


def pez(leng, s, dormido, id_):
    """Una especie por lenguaje, mirando a la derecha y centrada en (0,0)."""
    c = color_de(leng)
    osc = mezcla(c, "#2a0d2a", .35)
    F = lambda v: f"{v * s:.1f}"
    cuerpo = f'<ellipse rx="{F(1)}" ry="{F(.58)}" fill="{c}"/>'
    clip = f'<clipPath id="{id_}"><ellipse rx="{F(1)}" ry="{F(.58)}"/></clipPath>'
    cola = lambda col: f'<path class="cola" d="M{F(-.8)},0 L{F(-1.55)},{F(-.52)} Q{F(-1.3)},0 {F(-1.55)},{F(.52)}Z" fill="{col}"/>'
    if leng == "Java":  # pez payaso
        fr = "".join(f'<rect x="{F(x)}" y="{F(-.7)}" width="{F(w)}" height="{F(1.4)}" fill="#fff" stroke="{OSC}" stroke-width="1"/>' for x, w in ((.22, .24), (-.42, .24)))
        return (clip + cola(c) + f'<path d="M{F(-.5)},{F(-.45)} Q{F(-.1)},{F(-1)} {F(.4)},{F(-.45)}Z M{F(-.3)},{F(.48)} Q{F(0)},{F(.9)} {F(.2)},{F(.48)}Z" fill="{osc}"/>'
                + cuerpo + f'<g clip-path="url(#{id_})">{fr}</g>' + ojo(.68 * s, -.12 * s, max(1.7, .11 * s), dormido))
    if leng == "Python":  # cirujano azul de cola amarilla
        return (clip + cola(ORO) + f'<path d="M{F(-.7)},{F(-.35)} Q{F(0)},{F(-1.05)} {F(.65)},{F(-.35)}Z" fill="{osc}"/>' + cuerpo
                + f'<g clip-path="url(#{id_})"><path d="M{F(-1)},{F(-.3)} Q{F(-.1)},{F(-.62)} {F(.4)},{F(-.1)} Q{F(-.1)},{F(-.15)} {F(-.3)},{F(.2)} T{F(-1)},{F(.1)}Z" fill="#143a86"/></g>' + ojo(.65 * s, -.12 * s, max(1.7, .11 * s), dormido))
    if leng == "Kotlin":  # betta de aletas largas
        # Cola en abanico con rayos y aletas echadas hacia atrás.
        rayos = "".join(f'<path d="M{F(-.75)},0 Q{F(-1.5)},{F(k * .35)} {F(-2.1)},{F(k * .8)}" stroke="#fff" stroke-opacity=".35" stroke-width="1.3" fill="none"/>' for k in (-1, -.5, 0, .5, 1))
        return (f'<g class="cola"><path d="M{F(-.7)},0 C{F(-1.2)},{F(-.5)} {F(-1.7)},{F(-1.15)} {F(-2.35)},{F(-1.05)} Q{F(-2.05)},{F(-.6)} {F(-2.4)},{F(-.3)} Q{F(-2.1)},0 {F(-2.4)},{F(.3)} Q{F(-2.05)},{F(.6)} {F(-2.35)},{F(1.05)} C{F(-1.7)},{F(1.15)} {F(-1.2)},{F(.5)} {F(-.7)},0Z" fill="#ff6fa3"/>{rayos}</g>'
                f'<path d="M{F(.35)},{F(-.3)} C{F(.1)},{F(-.95)} {F(-.6)},{F(-1.05)} {F(-1.15)},{F(-.85)} Q{F(-.8)},{F(-.5)} {F(-.75)},{F(-.15)}Z M{F(.3)},{F(.3)} C{F(0)},{F(1)} {F(-.7)},{F(1.15)} {F(-1.25)},{F(.95)} Q{F(-.85)},{F(.5)} {F(-.75)},{F(.15)}Z" fill="#ff8fbd"/>'
                f'<path d="M{F(1.05)},{F(-.02)} C{F(.7)},{F(-.5)} {F(-.3)},{F(-.5)} {F(-.95)},0 C{F(-.3)},{F(.5)} {F(.7)},{F(.45)} {F(1.05)},{F(-.02)}Z" fill="{c}"/>'
                f'<path d="M{F(.3)},{F(.05)} q{F(-.3)},{F(.1)} {F(-.42)},{F(.42)} q{F(.35)},{F(.02)} {F(.5)},{F(-.3)}Z" fill="#ff8fbd"/>' + ojo(.68 * s, -.1 * s, max(1.8, .09 * s), dormido))
    if leng == "JavaScript":  # pez globo
        esp = "".join(f'<path d="M{F(.82 * math.cos(g))},{F(.82 * math.sin(g))} L{F(1.12 * math.cos(g))},{F(1.12 * math.sin(g))}" stroke="{osc}" stroke-width="2" stroke-linecap="round"/>' for g in [k * math.pi / 7 + .22 for k in range(14)])
        return (esp + f'<path class="cola" d="M{F(-.8)},0 l{F(-.45)},{F(-.3)} v{F(.6)}Z" fill="{osc}"/><circle r="{F(.88)}" fill="{c}"/><path d="M{F(-.75)},{F(.4)} Q0,{F(1.05)} {F(.75)},{F(.4)} Q0,{F(.62)} {F(-.75)},{F(.4)}Z" fill="#fffbe6"/>'
                + ojo(.42 * s, -.2 * s, max(2, .15 * s), dormido) + f'<ellipse cx="{F(.82)}" cy="{F(.1)}" rx="{F(.09)}" ry="{F(.13)}" fill="{osc}"/>')
    if leng == "TypeScript":  # pez ángel
        return (f'<path d="M{F(-.3)},{F(-.4)} Q{F(-.5)},{F(-1.5)} {F(-.95)},{F(-1.6)} Q{F(-.1)},{F(-1.4)} {F(.4)},{F(-.5)}Z M{F(-.3)},{F(.4)} Q{F(-.5)},{F(1.5)} {F(-.95)},{F(1.6)} Q{F(-.1)},{F(1.4)} {F(.4)},{F(.5)}Z" fill="{osc}"/>' + cola(c)
                + f'<path d="M{F(1)},0 Q{F(.2)},{F(-1)} {F(-.85)},0 Q{F(.2)},{F(1)} {F(1)},0Z" fill="{c}"/><path d="M{F(.3)},{F(-.5)} V{F(.5)} M{F(-.2)},{F(-.46)} V{F(.46)}" stroke="#24608a" stroke-width="{F(.14)}"/>' + ojo(.62 * s, -.08 * s, max(1.7, .1 * s), dormido))
    if leng == "Rust":  # cangrejo
        pat = "".join(f'<path d="M{F(l * .6)},{F(.2 + k * .12)} q{F(l * .5)},{F(-.1)} {F(l * .6)},{F(.45)}" stroke="{osc}" stroke-width="3" fill="none" stroke-linecap="round"/>' for l in (-1, 1) for k in range(3))
        return pat + f'<ellipse rx="{F(.95)}" ry="{F(.55)}" fill="{c}"/><circle cx="{F(-1.15)}" cy="{F(-.5)}" r="{F(.3)}" fill="{c}"/><circle cx="{F(1.15)}" cy="{F(-.5)}" r="{F(.3)}" fill="{c}"/>' + ojo(-.25 * s, -.5 * s, 2.4, dormido) + ojo(.25 * s, -.5 * s, 2.4, dormido)
    return cola(osc) + f'<path d="M{F(-.4)},{F(-.45)} Q0,{F(-1.05)} {F(.45)},{F(-.4)}Z" fill="{osc}"/>' + cuerpo + "".join(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(.09)}" fill="#fff" opacity=".7"/>' for x, y in ((-.4, -.1), (-.1, .18), (-.15, -.25), (.2, .02))) + ojo(.65 * s, -.12 * s, max(1.7, .11 * s), dormido)


def coral(x, y, largo, color, clave):
    a, out = azar(clave), []

    def rama(x, y, ang, l, g):
        x2, y2 = x + l * math.cos(ang), y - l * math.sin(ang)
        out.append(f'<path d="M{x:.1f},{y:.1f} L{x2:.1f},{y2:.1f}" stroke-width="{g:.1f}"/>')
        if g > 3.4:
            for dd in (a.uniform(.25, .6), -a.uniform(.25, .6)):
                rama(x2, y2, ang + dd, l * a.uniform(.66, .84), g * .74)
    rama(x, y, math.pi / 2 + a.uniform(-.1, .1), largo, largo * .34)
    return f'<g stroke="{color}" stroke-linecap="round" fill="none">{"".join(out)}</g>'


def acuario(lista):
    alto, arena = 500, 410
    p = [f'<rect width="{W}" height="{alto}" fill="url(#f)"/>']
    p.append("".join(f'<polygon points="{x},0 {x + w},0 {x + w * 2.3 + 60},{arena} {x + 60 - w * .6},{arena}" fill="url(#rayo)" class="t{i}"/>' for i, (x, w) in enumerate(((120, 46), (360, 70), (620, 40)))))
    p.append(f'<path d="M0,{arena + 10} V330 Q60,286 130,322 T260,340 T400,372 T560,350 T700,306 T846,330 V{arena + 10}Z" fill="#0a2340" opacity=".9"/>')
    p.append(burbujas("acu", 20, arena))
    for i, (x, h) in enumerate(((34, 120), (52, 84), (250, 74), (470, 92), (488, 60), (664, 80), (812, 132), (794, 92))):
        p.append(f'<g transform="translate({x} {arena + 12})"><path class="alga" style="animation-delay:-{i * .7:.1f}s" d="M0,0 q-12,{-h * .25:.0f} 0,{-h * .5:.0f} t0,{-h * .5:.0f}" stroke="{("#2f9e62", "#4fbf6a", "#1f8a70")[i % 3]}" stroke-width="7" stroke-linecap="round" fill="none"/></g>')
    for i, (x, l, c) in enumerate(((118, 36, "#ff6f91"), (176, 24, "#ff9a4d"), (330, 28, "#b77bff"), (560, 26, "#ff7d6b"), (724, 38, "#ff5f8f"), (768, 24, "#ffd65c"))):
        p.append(coral(x, arena + 14, l, c, f"coral{i}"))
    vivos = sorted((r for r in lista if r["dias"] <= 45), key=lambda r: r["nombre"])
    dorm = sorted((r for r in lista if r["dias"] > 45), key=lambda r: azar(r["nombre"]).random())
    est = []
    for i, r in enumerate(vivos):
        z = azar(r["nombre"])
        s = 13 + 3.4 * math.log2(r["commits"] + 1)
        der = z.random() < .5
        y = 92 + (i + .5 + z.uniform(-.25, .25)) / len(vivos) * (arena - 215)
        if r["lenguaje"] == "Rust":
            y = arena - 4
        x0 = round(80 + (i * .618 % 1) * (W - 160))
        ini, fin = (-s * 2.6, W + s * 2.6) if der else (W + s * 2.6, -s * 2.6)
        dur = z.uniform(26, 48)
        avance = (x0 - ini) / (fin - ini)  # arranca repartidos, no todos en la orilla
        est.append(f".p{i}{{--a:{ini - x0:.0f}px;--b:{fin - x0:.0f}px;animation:nada {dur:.1f}s linear -{dur * avance:.1f}s infinite}}")
        p.append(f'<g transform="translate({x0} {y:.0f})"><g class="p{i}"><g class="ond" style="animation-delay:-{z.uniform(0, 4):.1f}s"><g{"" if der else " transform=\"scale(-1 1)\""}>{pez(r["lenguaje"], s, False, f"v{i}")}</g>'
                 + T(0, s * (1.15 if r["lenguaje"] == "Kotlin" else .58) + 17, r["nombre"], 10.5, "#cfeaf5", ancla="middle", extra=' opacity=".85"') + "</g></g></g>")
    p.append(f'<path d="M0,{arena + 6} Q70,{arena - 10} 150,{arena + 4} T320,{arena + 2} T500,{arena + 6} T680,{arena} T846,{arena + 6} V{alto} H0Z" fill="url(#arena)"/>')
    for j, r in enumerate(dorm):  # duermen en dos filas sobre la arena
        z, fila = azar(r["nombre"]), j % 2
        s = 10 + 2 * math.log2(r["commits"] + 1)
        x = 44 + (j + .5) / len(dorm) * (W - 88)
        y = arena + (2 if fila == 0 else 27)
        p.append(f'<ellipse cx="{x:.0f}" cy="{y + s * .62:.0f}" rx="{s * 1.1:.0f}" ry="3.5" fill="#0a1226" opacity=".35"/><g transform="translate({x:.0f} {y:.0f}) rotate({z.uniform(-9, 9):.0f})"><g{" transform=\"scale(-1 1)\"" if z.random() < .5 else ""} opacity=".92">{pez(r["lenguaje"], s, True, f"d{j}")}</g></g>'
                 + (f'<g transform="translate({x + s * .6:.0f} {y - s:.0f})"><text class="zz" style="animation-delay:-{z.uniform(0, 4):.1f}s" font-size="12" font-weight="700" fill="#e8f4ff">z</text></g>' if j % 2 == 0 else ""))
    p.append(titulo("Cada pez es un repo"))
    p.append(T(28, 68, "Los que duermen llevan más de 45 días sin cambios.", 13, TENUE))
    return svg(alto, "".join(p), vertical("f", (0, MAR3), (.8, "#0a2342"), (1, "#0a1c36"))
               + vertical("arena", (0, "#d9a866"), (.22, "#a8744f"), (.58, "#4a3346"), (1, PAGINA))
               + '<linearGradient id="rayo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fe8ff" stop-opacity="0"/><stop offset=".25" stop-color="#8fe8ff" stop-opacity=".15"/><stop offset="1" stop-color="#8fe8ff" stop-opacity="0"/></linearGradient>',
               css_burbujas(arena) + "@keyframes nada{from{transform:translateX(var(--a))}to{transform:translateX(var(--b))}}"
               "@keyframes ond{0%,100%{transform:translateY(-6px)}50%{transform:translateY(6px)}}.ond{animation:ond 4s ease-in-out infinite}"
               "@keyframes cola{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.84)}}.cola{transform-origin:-12px 0;animation:cola .9s ease-in-out infinite}"
               "@keyframes alga{0%,100%{transform:skewX(-8deg)}50%{transform:skewX(8deg)}}.alga{animation:alga 5s ease-in-out infinite}"
               "@keyframes zz{0%{transform:translate(0,0);opacity:0}20%{opacity:.95}100%{transform:translate(10px,-24px);opacity:0}}.zz{animation:zz 4s ease-out infinite}" + "".join(est),
               "Acuario de repos: cada repo público es un pez y cada lenguaje es una especie")
