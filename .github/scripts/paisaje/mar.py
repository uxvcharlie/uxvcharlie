"""Atardecer con fastfetch, volcanes y faro; y el mar: lenguajes, visitantes y acuario."""
import math
import sys
from datetime import date
from base import *

sys.path[:0] = [str(REPO / ".github/scripts/neofetch"), str(REPO / ".github/scripts/visitantes")]
import muro
import tarjeta as neo
import json


def ola(y, color, alto, amp=10, op=1, dur=14, largo=160):
    d = f"M-{largo * 2},{y} " + f"q{largo / 4},{-amp} {largo / 2},0 t{largo / 2},0 " * 10 + f"V{alto} H-{largo * 2}Z"
    return f'<path d="{d}" fill="{color}" opacity="{op}" class="ola" style="animation-duration:{dur}s"/>'


# ---------- atardecer ----------

def atardecer(d, kernel, encendido, ultimo):
    alto, hz = 776, 640  # hz = línea del horizonte
    LE, FI, mx, my = 7.8, 15.6, 30, 74
    arte = json.loads((REPO / ".github/scripts/neofetch/arte-avatar.json").read_text())
    p = []
    # Sol y nubes.
    sx = 452
    p.append(f'<circle cx="{sx}" cy="{hz - 26}" r="250" fill="url(#solh)"/><circle cx="{sx}" cy="{hz - 26}" r="62" fill="url(#sol)"/>')
    a = azar("nubes")
    for i, (x, y, w, c, o) in enumerate(((120, 508, 250, "#ff8f7a", .30), (700, 486, 300, "#ff9f6b", .26), (410, 540, 220, "#ffd08a", .34), (610, 566, 260, "#ffb36b", .34), (180, 562, 200, "#ff9a7a", .30))):
        p.append(f'<g class="nube" style="animation-duration:{40 + i * 9}s">' + "".join(
            f'<rect x="{x - w / 2 + a.uniform(-24, 24) + k * 14:.0f}" y="{y + k * 7}" width="{w * (1 - k * .24):.0f}" height="7" rx="3.5" fill="{c}" opacity="{o}"/>' for k in range(3)) + "</g>")
    p.append("".join(f'<path d="M{x},{y} q5,-6 9,0 q4,-6 9,0" fill="none" stroke="#3a1838" stroke-width="2" stroke-linecap="round" class="ave" style="animation-delay:-{k}s"/>'
                     for k, (x, y) in enumerate(((524, 520), (548, 534), (506, 540)))))
    # Cordillera lejana, Momotombo y Momotombito.
    p.append(f'<path d="M0,{hz} V604 Q60,586 120,600 T250,596 T380,614 T520,618 T660,606 T780,598 T846,604 V{hz}Z" fill="#a8405a" opacity=".75"/>')
    p.append(f'<g class="humo"><circle cx="206" cy="462" r="9" fill="#ffd9c9" opacity=".5"/><circle cx="217" cy="448" r="13" fill="#ffd9c9" opacity=".34"/><circle cx="234" cy="432" r="17" fill="#ffd9c9" opacity=".2"/></g>')
    p.append(f'<path d="M34,{hz} C104,600 150,540 188,482 L196,474 L206,478 L215,473 L223,482 C262,540 312,602 384,{hz}Z" fill="url(#volcan)"/>')
    p.append(f'<path d="M223,482 C262,540 312,602 384,{hz} H262 C250,590 236,530 215,473Z" fill="#ff8a5c" opacity=".30"/>')
    p.append(f'<path d="M334,{hz} C352,622 366,604 378,592 L386,592 C400,606 414,624 432,{hz}Z" fill="#4a1a45"/>')
    # Agua: reflejo del sol y olas que bajan hacia el turquesa.
    p.append(f'<rect y="{hz}" width="{W}" height="{alto - hz}" fill="url(#agua)"/>')
    for i in range(13):
        w = 120 - abs(i - 3) * 7 + a.uniform(-18, 18)
        p.append(f'<rect x="{sx - w / 2 + a.uniform(-12, 12):.0f}" y="{hz + 5 + i * 8.4:.0f}" width="{w:.0f}" height="3.2" rx="1.6" fill="#ffe2a0" opacity="{.8 - i * .052:.2f}" class="t{i % 3}b"/>')
    p.append(ola(706, "#1d6f7c", alto, 9, .55, 17))
    # Faro sobre la roca, a la derecha.
    fx, ly = 716, 470
    if encendido:
        for lado, k in ((1, "a"), (-1, "b")):
            fin = fx + lado * 640
            p.append(f'<polygon points="{fx},{ly - 5} {fin},{ly - 84} {fin},{ly + 66}" fill="url(#haz{"R" if lado == 1 else "L"})" class="haz {k}"/>')
        p.append(f'<circle cx="{fx}" cy="{ly}" r="56" fill="url(#lampara)" class="pulso"/>')
    by, ht = 634, 146
    for i in range(5):
        y0, y1 = by - ht + i * ht / 5, by - ht + (i + 1) * ht / 5
        a0, a1 = (17 + (y - (by - ht)) / ht * 14 for y in (y0, y1))
        p.append(f'<polygon points="{fx - a0:.1f},{y0:.1f} {fx + a0:.1f},{y0:.1f} {fx + a1:.1f},{y1:.1f} {fx - a1:.1f},{y1:.1f}" fill="{"#d8334a" if i % 2 == 0 else "#fff3e6"}"/>')
    p.append(f'<polygon points="{fx + 4},{by - ht} {fx + 17},{by - ht} {fx + 31},{by} {fx + 8},{by}" fill="#2a0f2e" opacity=".26"/>')
    p.append(f'<rect x="{fx - 25}" y="{by - ht - 5}" width="50" height="7" rx="2" fill="#2a1230"/><rect x="{fx - 14}" y="{ly - 13}" width="28" height="27" fill="{"#fff8d6" if encendido else "#2a1a3a"}" stroke="#2a1230" stroke-width="3"/>'
             f'<path d="M{fx - 19},{ly - 13} Q{fx},{ly - 40} {fx + 19},{ly - 13}Z" fill="#d8334a"/><path d="M{fx},{ly - 28} v-12" stroke="#2a1230" stroke-width="3"/>'
             f'<rect x="{fx - 6}" y="{by - 27}" width="12" height="27" rx="6" fill="#2a1230"/>')
    p.append(f'<path d="M{fx - 128},{alto} C{fx - 112},700 {fx - 84},650 {fx - 44},632 L{fx + 40},630 C{fx + 78},646 {fx + 104},676 {W + 10},690 V{alto}Z" fill="#241232"/>'
             f'<path d="M{fx - 84},664 Q{fx - 60},642 {fx - 40},634 L{fx + 36},632 Q{fx},650 {fx - 30},652Z" fill="#57305a" opacity=".8"/>')
    for x, h in ((800, 88), (826, 66)):  # palmeras
        p.append(f'<g transform="translate({x} 688)"><g class="palma"><path d="M0,0 Q-5,{-h / 2} 3,{-h}" stroke="#1a0c26" stroke-width="5" fill="none"/>'
                 + "".join(f'<path d="M3,{-h} q{dx * .5:.0f},{dy - 12} {dx},{dy}" stroke="#1a0c26" stroke-width="4" fill="none" stroke-linecap="round"/>' for dx, dy in ((-26, 6), (-20, -8), (22, -8), (28, 6), (4, 14), (-10, 14))) + "</g></g>")
    p.append(ola(730, "#13616f", alto, 8, .85, 12) + ola(752, MAR0, alto, 7, 1, 9))
    # fastfetch, con el arte del avatar pintado de atardecer.
    ff = [prompt("fastfetch", ORO, 30, 44)]
    n = len(arte)
    for f, fila in enumerate(arte):
        col, tr = 0, []
        base = mezcla("#ffe27a", "#ff8a5c", f / n * 2) if f < n / 2 else mezcla("#ff8a5c", "#ffb3d1", f / n * 2 - 1)
        for t, c in fila:
            if c:
                r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
                color = mezcla("#6a3a7a", base, min(1, .35 + r / 255 * .75)) if r > g + 20 else mezcla("#6b4a8a", "#fff6ea", r / 255)
                tr.append(f'<tspan x="{mx + col * LE:.1f}" fill="{color}">{escape(t)}</tspan>')
            col += len(t)
        ff.append(f'<text y="{my + (f + .8) * FI:.1f}" font-size="13" font-weight="700">{"".join(tr)}</text>')
    ix = 474
    info = [("OS", "Arch Linux x86_64"), ("WM", "Hyprland"), ("Kernel", kernel), ("Uptime", neo.tiempo_desde(date.fromisoformat(d["creada"]), date.today())),
            ("Repos", d["repos"]), ("Commits", f"{d['commits']:,}"), ("Contribuciones", f"{d['contribuciones']:,}"), ("Estrellas", d["estrellas"]),
            ("Faro", f"{'encendido' if encendido else 'apagado'}, último push {ultimo}")]
    ff.append(f'<text x="{ix}" y="116" font-size="19" font-weight="700"><tspan fill="{ORO}">uxvcharlie</tspan><tspan fill="{TEXTO}">@</tspan><tspan fill="{NARANJA}">arch</tspan></text>')
    ff.append(f'<rect x="{ix}" y="128" width="190" height="2" rx="1" fill="url(#raya)"/>')
    for i, (k, v) in enumerate(info):
        ff.append(f'<text x="{ix}" y="{156 + i * 24}" font-size="14"><tspan fill="{ORO}" font-weight="700">{k}</tspan><tspan fill="{TEXTO}">: {escape(str(v))}</tspan></text>')
    for i, c in enumerate((VINO, CORAL, NARANJA, ORO, VERDE, TURQUESA, CELESTE, VIOLETA)):
        ff.append(f'<rect x="{ix + i * 27}" y="378" width="27" height="17" fill="{c}"/>')
    baja = 34  # el paisaje baja un poco para que el arte del avatar respire
    return svg(alto + baja, f'<rect width="{W}" height="{hz + baja + 2}" fill="url(#cielo)"/>' + estrellas("ocaso", 4, 4, W - 4, 330, 70, .6, ((0, 28, 260, 50), (468, 96, 810, 400), (30, 74, 440, 420))) + f'<g transform="translate(0 {baja})">{"".join(p)}</g>' + "".join(ff),
               vertical("cielo", (0, CIELO4), (.34, "#5e2570"), (.60, "#97305f"), (.80, "#e0573f"), (.93, "#ff9a45"), (1, "#ffc768"))
               + vertical("agua", (0, "#f08a4b"), (.14, "#b9566a"), (.42, "#4b5a80"), (.75, "#1a6878"), (1, MAR0))
               + vertical("sol", "#fffbe0", "#ffd65c", "#ff9a45") + halo("solh", "#ffd27a", .85) + halo("lampara", "#fff6c8", .95)
               + vertical("volcan", "#7a2a55", "#4a1a45", "#32123a")
               + f'<linearGradient id="raya"><stop offset="0" stop-color="{ORO}"/><stop offset="1" stop-color="{VINO}"/></linearGradient>'
               + '<linearGradient id="hazR"><stop offset="0" stop-color="#fff6c8" stop-opacity=".8"/><stop offset="1" stop-color="#ffe08a" stop-opacity="0"/></linearGradient>'
               + '<linearGradient id="hazL" x1="1" x2="0"><stop offset="0" stop-color="#fff6c8" stop-opacity=".8"/><stop offset="1" stop-color="#ffe08a" stop-opacity="0"/></linearGradient>',
               f"@keyframes giro{{0%,100%{{transform:scaleX(1)}}50%{{transform:scaleX(-1)}}}}.haz{{transform-origin:{fx}px {ly}px;animation:giro 8s ease-in-out infinite}}"
               "@keyframes ola{to{transform:translateX(160px)}}.ola{animation:ola linear infinite}"
               "@keyframes br{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.72)}}"
               f".t0b,.t1b,.t2b{{transform-origin:{sx}px 0;animation:br 3s ease-in-out infinite}}.t1b{{animation-duration:4.2s}}.t2b{{animation-duration:2.4s}}"
               "@keyframes nube{0%,100%{transform:translateX(-16px)}50%{transform:translateX(16px)}}.nube{animation:nube ease-in-out infinite}"
               "@keyframes humo{0%{transform:translate(0,8px);opacity:0}40%{opacity:1}100%{transform:translate(20px,-22px);opacity:0}}.humo{animation:humo 7s ease-out infinite}"
               "@keyframes pulso{0%,100%{opacity:.6}50%{opacity:1}}.pulso{animation:pulso 3s ease-in-out infinite}"
               ".ave{animation:flota 4s ease-in-out infinite}"
               "@keyframes palma{0%,100%{transform:rotate(-1.5deg)}50%{transform:rotate(2deg)}}.palma{animation:palma 5s ease-in-out infinite}",
               "fastfetch de uxvcharlie sobre un atardecer con el Momotombo y un faro que gira cuando hay commits recientes")


# ---------- bajo el agua ----------

def burbujas(clave, n, alto):
    a = azar(clave)
    return "".join(f'<circle cx="{a.uniform(10, W - 10):.0f}" cy="{alto + 6}" r="{a.uniform(1.6, 5):.1f}" fill="#d8fbff" fill-opacity=".10" stroke="#d8fbff" stroke-opacity=".55" '
                   f'class="bur" style="animation-duration:{a.uniform(7, 14):.1f}s;animation-delay:-{a.uniform(0, 14):.1f}s"/>' for _ in range(n))


def css_burbujas(alto):
    return f"@keyframes bur{{0%{{transform:translate(0,0)}}50%{{transform:translate(9px,-{alto / 2:.0f}px)}}88%{{opacity:1}}100%{{transform:translate(0,-{alto + 14}px);opacity:0}}}}.bur{{animation:bur linear infinite}}"


def medusa(x, y, s, c, k):
    t = "".join(f'<path d="M{dx * s:.0f},{s * .1:.0f} q{s * .22:.0f},{s * .5:.0f} 0,{s} t0,{s * l:.0f}" stroke="{c}" stroke-width="{2 if abs(dx) > .4 else 3}" fill="none" opacity=".6" stroke-linecap="round"/>'
                for dx, l in ((-.62, .5), (-.3, .9), (0, 1.1), (.3, .8), (.62, .4)))
    return (f'<g transform="translate({x} {y})"><g class="medusa" style="animation-delay:-{k}s"><circle r="{s * 2}" fill="{c}" opacity=".07"/><circle r="{s * 1.4}" fill="{c}" opacity=".08"/><g class="tent">{t}</g>'
            f'<path d="M{-s},{s * .15:.0f} C{-s},{-s * 1.1:.0f} {s},{-s * 1.1:.0f} {s},{s * .15:.0f} q{-s * .25:.1f},{s * .22:.0f} {-s * .5:.1f},0 t{-s * .5:.1f},0 t{-s * .5:.1f},0 t{-s * .5:.1f},0Z" fill="{c}" opacity=".8"/>'
            f'<path d="M{-s * .6:.0f},{-s * .2:.0f} Q{-s * .4:.0f},{-s * .62:.0f} {s * .05:.0f},{-s * .62:.0f}" stroke="#fff" stroke-opacity=".6" stroke-width="3" fill="none" stroke-linecap="round"/></g></g>')


def lenguajes(filas):
    filas = filas[:7]
    alto, suma, mayor = 330, sum(f[1] for f in filas), filas[0][1]
    unidad = lambda b: f"{b / 1048576:.1f}M" if b >= 1048576 else f"{b / 1024:.0f}K"
    p = [f'<rect width="{W}" height="{alto}" fill="url(#f)"/>', burbujas("len", 14, alto),
         medusa(748, 112, 40, VIOLETA, 0), medusa(688, 234, 20, CORAL, 2), medusa(792, 256, 17, CELESTE, 4), prompt("df -h --lenguajes", CORAL)]
    for i, (n, b, repo) in enumerate(filas):
        y, c = 86 + i * 33, color_de(n)
        w = max(8, 250 * b / mayor)
        p.append(T(28, y, n, 15, c, True) + T(136, y, unidad(b), 13, TENUE)
                 + f'<rect x="196" y="{y - 12}" width="250" height="14" rx="7" fill="#fff" opacity=".07"/><rect x="196" y="{y - 12}" width="{w:.0f}" height="14" rx="7" fill="{c}"/>'
                 + T(508, y, f"{b / suma * 100:.1f}%", 14, TEXTO, True, "end") + T(524, y, "/" + (repo if len(repo) < 15 else repo[:14] + "…"), 12, TENUE))
    return svg(alto, "".join(p), vertical("f", MAR1, MAR2), css_burbujas(alto)
               + "@keyframes medusa{0%,100%{transform:translateY(9px) scale(1.04,.96)}50%{transform:translateY(-11px) scale(.95,1.05)}}.medusa{animation:medusa 6s ease-in-out infinite}"
               "@keyframes tent{0%,100%{transform:skewX(-7deg)}50%{transform:skewX(7deg)}}.tent{animation:tent 5s ease-in-out infinite}",
               "Lenguajes que más uso: " + ", ".join(f[0] for f in filas))


def visitantes(firmas):
    alto, r = 250, 50
    rec = sorted(firmas, key=lambda f: f["fecha"], reverse=True)[:5]
    p, defs = [f'<rect width="{W}" height="{alto}" fill="url(#f)"/>', burbujas("vis", 18, alto), prompt("tail visitantes.log", VIOLETA),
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
    return svg(alto, "".join(p), vertical("f", MAR2, MAR3) + defs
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
    p.append(prompt("ls ~/repos --como-peces", CELESTE))
    p.append(T(28, 62, f"{len(vivos)} nadan, {len(dorm)} duermen porque llevan más de 45 días sin push.", 12.5, TENUE))
    return svg(alto, "".join(p), vertical("f", (0, MAR3), (.8, "#0a2342"), (1, "#0a1c36"))
               + vertical("arena", (0, "#d9a866"), (.22, "#a8744f"), (.58, "#4a3346"), (1, PAGINA))
               + '<linearGradient id="rayo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fe8ff" stop-opacity="0"/><stop offset=".25" stop-color="#8fe8ff" stop-opacity=".15"/><stop offset="1" stop-color="#8fe8ff" stop-opacity="0"/></linearGradient>',
               css_burbujas(arena) + "@keyframes nada{from{transform:translateX(var(--a))}to{transform:translateX(var(--b))}}"
               "@keyframes ond{0%,100%{transform:translateY(-6px)}50%{transform:translateY(6px)}}.ond{animation:ond 4s ease-in-out infinite}"
               "@keyframes cola{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.84)}}.cola{transform-origin:-12px 0;animation:cola .9s ease-in-out infinite}"
               "@keyframes alga{0%,100%{transform:skewX(-8deg)}50%{transform:skewX(8deg)}}.alga{animation:alga 5s ease-in-out infinite}"
               "@keyframes zz{0%{transform:translate(0,0);opacity:0}20%{opacity:.95}100%{transform:translate(10px,-24px);opacity:0}}.zz{animation:zz 4s ease-out infinite}" + "".join(est),
               "Acuario de repos: cada repo público es un pez y cada lenguaje es una especie")
