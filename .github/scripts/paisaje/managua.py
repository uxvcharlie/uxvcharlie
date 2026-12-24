"""Managua ahora mismo: el Momotombo y un faro, con la hora, el clima y la luna de verdad."""
import math

import cielo
from base import *

HZ = 640          # línea del horizonte
BAJA = -216       # el paisaje se dibuja desde y=216; lo de arriba no se usa
FX, LAMPARA = 716, 470


def ola(y, color, alto, amp=10, op=1, dur=14, largo=160):
    d = f"M-{largo * 2},{y} " + f"q{largo / 4},{-amp} {largo / 2},0 t{largo / 2},0 " * 10 + f"V{alto} H-{largo * 2}Z"
    return f'<path d="{d}" fill="{color}" opacity="{op}" class="ola" style="animation-duration:{dur}s"/>'


def astro_rey(x, y, bajo, tapado):
    """El sol: grande y dorado cerca del horizonte, más chico y blanco en lo alto."""
    r = 40 + 22 * bajo
    op = .28 if tapado else 1
    return (f'<g opacity="{op}"><circle cx="{x:.0f}" cy="{y:.0f}" r="{r * (3 + bajo):.0f}" fill="url(#solh)"/>'
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="url(#sol)"/></g>')


def astro_luna(x, y, f, tapado):
    r, k = 34, abs(math.cos(2 * math.pi * f)) * 34
    creciente = f < .5
    gibosa = .25 < f < .75
    lit = f"M0,{-r} A{r},{r} 0 0 1 0,{r} A{k:.1f},{r} 0 0 {1 if gibosa else 0} 0,{-r}Z"
    mares = "".join(f'<circle cx="{a}" cy="{b}" r="{c}" fill="#c3cbe6" opacity=".55"/>' for a, b, c in ((-9, -10, 8), (8, -3, 5.5), (-4, 11, 6.5), (13, 13, 4), (15, -15, 3)))
    return (f'<g transform="translate({x:.0f} {y:.0f})" opacity="{.3 if tapado else 1}"><circle r="120" fill="url(#lunah)"/>'
            f'<circle r="{r}" fill="#2a3566" opacity=".6"/><g transform="rotate(-18)"><g{"" if creciente else " transform=\"scale(-1 1)\""}>'
            f'<clipPath id="lit"><path d="{lit}"/></clipPath><path d="{lit}" fill="#fbf7e6"/><g clip-path="url(#lit)">{mares}</g></g></g></g>')


def nubes(cuantas, color, clase, noche):
    a, p = azar("nubes"), []
    op = {"despejado": .32, "nublado": .5, "lluvia": .62, "tormenta": .72}[clase]
    for i in range(cuantas):
        x, y, w = a.uniform(20, W - 20), a.uniform(452, 584), a.uniform(170, 310)
        p.append(f'<g class="nube" style="animation-duration:{40 + i * 7}s">' + "".join(
            f'<rect x="{x - w / 2 + a.uniform(-24, 24) + k * 14:.0f}" y="{y + k * 7:.0f}" width="{w * (1 - k * .24):.0f}" height="7" rx="3.5" fill="{color}" opacity="{op * (1 - .45 * noche):.2f}"/>' for k in range(3)) + "</g>")
    if clase != "despejado":  # nubarrones de base plana
        osc = mezcla(color, "#141a30", {"nublado": .25, "lluvia": .5, "tormenta": .66}[clase] + .2 * noche)
        for i, (x, y, s) in enumerate(((120, 474, 1.15), (330, 456, .95), (520, 480, 1.1), (742, 452, 1.0), (640, 500, .7))):
            p.append(f'<g class="nube" style="animation-duration:{52 + i * 9}s"><path transform="translate({x} {y}) scale({s})" '
                     f'd="M-104,20 a24,24 0 0 1 10,-44 a38,38 0 0 1 62,-22 a48,48 0 0 1 80,10 a32,32 0 0 1 46,30 a15,15 0 0 1 4,26Z" fill="{osc}" opacity=".9"/></g>')
    return "".join(p)


def lluvia(clase, noche):
    a = azar("lluvia")
    n = 110 if clase == "tormenta" else 75
    p = "".join(f'<path d="M{a.uniform(-10, W + 60):.0f},470 l-7,26" class="gota" style="animation-duration:{a.uniform(.55, .95):.2f}s;animation-delay:-{a.uniform(0, 1):.2f}s"/>' for _ in range(n))
    aros = "".join(f'<ellipse cx="{a.uniform(20, 600):.0f}" cy="{a.uniform(650, 700):.0f}" rx="9" ry="2.4" class="aro" style="animation-delay:-{a.uniform(0, 1.6):.1f}s"/>' for _ in range(22))
    rayo = (f'<rect y="{-BAJA}" width="{W}" height="{HZ + BAJA}" fill="#dfe6ff" class="destello"/><path d="M548,486 L522,540 L542,540 L514,606 L570,528 L548,528 L570,486Z" fill="#fff8d0" class="relampago"/>'
            if clase == "tormenta" else "")
    return rayo + f'<g stroke="#d8ecff" stroke-width="1.6" stroke-linecap="round" opacity="{.75 - .2 * noche:.2f}">{p}</g><g fill="none" stroke="#d8ecff" stroke-width="1.2">{aros}</g>'


def fuegos():
    """Cohetes que suben desde el lago y revientan sobre el Momotombo, con su reflejo en el agua."""
    p = []
    for i, (x, y, r, c, c2, dur, ret) in enumerate((
            (196, 432, 74, ORO, CORAL, 5.2, 0), (92, 480, 50, CELESTE, "#ffffff", 4.6, 1.7), (318, 486, 58, "#ff6fa3", ORO, 5.8, 3.1),
            (430, 424, 66, TURQUESA, "#fff6c8", 6.1, .8), (560, 478, 54, VIOLETA, CELESTE, 4.9, 2.4), (258, 528, 38, VERDE, ORO, 5.4, 4.0),
            (640, 414, 46, CORAL, "#fff6c8", 5.6, 3.6), (128, 398, 44, NARANJA, "#ff6fa3", 6.4, 5.0), (488, 540, 34, ORO, "#ffffff", 4.4, 1.1))):
        t = f"animation-duration:{dur}s;animation-delay:-{ret}s"
        n = 18 if r > 45 else 14
        rayos = "".join(f'<path d="M0,{-r * .34:.0f} V{-r * .86:.0f}" transform="rotate({k * 360 / n:.0f})"/>' for k in range(n))
        puntas = "".join(f'<circle cy="{-r}" r="3.2" transform="rotate({k * 360 / n:.0f})"/>' for k in range(n))
        dentro = "".join(f'<circle cy="{-r * .5:.0f}" r="2" transform="rotate({(k + .5) * 360 / n:.0f})"/>' for k in range(n))
        p.append(f'<g transform="translate({x} {y})"><path d="M0,0 v16" stroke="{c2}" stroke-width="2.6" stroke-linecap="round" class="cohete" style="--d:{HZ - y}px;{t}"/>'
                 f'<g class="estalla" style="{t}"><circle r="{r * 1.25:.0f}" fill="{c}" opacity=".1"/><g stroke="{c}" stroke-width="2.8" stroke-linecap="round">{rayos}</g><g fill="{c}">{puntas}</g><g fill="{c2}">{dentro}</g></g></g>'
                 f'<ellipse cx="{x}" cy="{HZ + 26 + (i % 3) * 9}" rx="{r * .8:.0f}" ry="7" fill="{c}" class="brilla" style="{t}"/>')
    return "".join(p)


def escena(encendido: bool, ultimo: str, d: dict) -> str:
    """d son los datos de cielo.clima(); el faro se enciende si hubo un push en las últimas 24 horas."""
    alto = 776
    col, noche = cielo.paleta(d)
    clase, texto = cielo.estado(d["codigo"], d["nubes"])
    tapado, moja = clase in ("lluvia", "tormenta") or d["nubes"] > 88, clase in ("lluvia", "tormenta")
    p, a = [], azar("reflejo")

    # Sol o luna, y por dónde cae su reflejo.
    avance, rx = cielo.sol(d), None
    if tapado:
        pass  # con el cielo cerrado no se ven ni el sol ni la luna
    elif avance is not None:
        bajo = 1 - math.sin(math.pi * avance)
        rx, ry = 600 - 148 * avance, HZ - 26 - 190 * (1 - bajo)
        p.append(astro_rey(rx, ry, bajo, tapado))
    elif (l := cielo.luna(d)):
        rx = 610 - 250 * l[0]
        p.append(astro_luna(rx, HZ - 44 - 190 * math.sin(math.pi * l[0]), l[1], tapado))
    p.append(nubes(2 + round(d["nubes"] / 14), col["nube"], clase, noche))
    if not moja and noche < .7:
        p.append("".join(f'<path d="M{x},{y} q5,-6 9,0 q4,-6 9,0" fill="none" stroke="{col["v3"]}" stroke-width="2" stroke-linecap="round" class="ave" style="animation-delay:-{k}s"/>'
                         for k, (x, y) in enumerate(((524, 520), (548, 534), (506, 540)))))

    # Cordillera lejana, Momotombo y Momotombito.
    p.append(f'<path d="M0,{HZ} V604 Q60,586 120,600 T250,596 T380,614 T520,618 T660,606 T780,598 T846,604 V{HZ}Z" fill="{col["lejos"]}" opacity=".8"/>')
    p.append('<g class="humo" fill="#ffe6dc"><circle cx="206" cy="462" r="9" opacity=".45"/><circle cx="217" cy="448" r="13" opacity=".3"/><circle cx="234" cy="434" r="16" opacity=".18"/></g>')
    if cielo.fiesta(d):
        p.append(fuegos())
    p.append(f'<path d="M34,{HZ} C104,600 150,540 188,482 L196,474 L206,478 L215,473 L223,482 C262,540 312,602 384,{HZ}Z" fill="url(#volcan)"/>')
    p.append(f'<path d="M223,482 C262,540 312,602 384,{HZ} H262 C250,590 236,530 215,473Z" fill="{col["lado"]}" opacity=".28"/>')
    p.append(f'<path d="M334,{HZ} C352,622 366,604 378,592 L386,592 C400,606 414,624 432,{HZ}Z" fill="{col["v2"]}"/>')

    # Agua, reflejo y olas que bajan hacia el turquesa del casete.
    p.append(f'<rect y="{HZ}" width="{W}" height="{alto - HZ}" fill="url(#agua)"/>')
    if rx is not None and not tapado:
        for i in range(13):
            w = (120 if avance is not None else 78) - abs(i - 3) * 6 + a.uniform(-16, 16)
            p.append(f'<rect x="{rx - w / 2 + a.uniform(-12, 12):.0f}" y="{HZ + 5 + i * 8.4:.0f}" width="{w:.0f}" height="3.2" rx="1.6" fill="{col["reflejo"]}" opacity="{.8 - i * .052:.2f}" class="b{i % 3}"/>')
    p.append(ola(706, col["a4"], alto, 9, .6, 17))

    # Faro: la lámpara se enciende con un push reciente. De día el haz casi no se nota.
    if encendido:
        fuerza = .32 + .68 * min(1, noche * 2.2)
        for lado, k in ((1, "a"), (-1, "b")):
            fin = FX + lado * 640
            p.append(f'<g opacity="{fuerza:.2f}"><polygon points="{FX},{LAMPARA - 5} {fin},{LAMPARA - 84} {fin},{LAMPARA + 66}" fill="url(#haz{"R" if lado == 1 else "L"})" class="haz {k}"/></g>')
        p.append(f'<circle cx="{FX}" cy="{LAMPARA}" r="56" fill="url(#lampara)" class="pulso"/>')
    by, ht = 634, 146
    sombra = noche * .42
    for i in range(5):
        y0, y1 = by - ht + i * ht / 5, by - ht + (i + 1) * ht / 5
        a0, a1 = (17 + (y - (by - ht)) / ht * 14 for y in (y0, y1))
        p.append(f'<polygon points="{FX - a0:.1f},{y0:.1f} {FX + a0:.1f},{y0:.1f} {FX + a1:.1f},{y1:.1f} {FX - a1:.1f},{y1:.1f}" fill="{mezcla("#d8334a" if i % 2 == 0 else "#fff3e6", "#1a1f4a", sombra)}"/>')
    p.append(f'<polygon points="{FX + 4},{by - ht} {FX + 17},{by - ht} {FX + 31},{by} {FX + 8},{by}" fill="#1a0f2e" opacity=".24"/>')
    p.append(f'<rect x="{FX - 25}" y="{by - ht - 5}" width="50" height="7" rx="2" fill="#2a1230"/><rect x="{FX - 14}" y="{LAMPARA - 13}" width="28" height="27" fill="{"#fff8d6" if encendido else "#2a1a3a"}" stroke="#2a1230" stroke-width="3"/>'
             f'<path d="M{FX - 19},{LAMPARA - 13} Q{FX},{LAMPARA - 40} {FX + 19},{LAMPARA - 13}Z" fill="{mezcla("#d8334a", "#1a1f4a", sombra)}"/><path d="M{FX},{LAMPARA - 28} v-12" stroke="#2a1230" stroke-width="3"/>'
             f'<rect x="{FX - 6}" y="{by - 27}" width="12" height="27" rx="6" fill="#2a1230"/>')
    p.append(f'<path d="M{FX - 128},{alto} C{FX - 112},700 {FX - 84},650 {FX - 44},632 L{FX + 40},630 C{FX + 78},646 {FX + 104},676 {W + 10},690 V{alto}Z" fill="{col["roca"]}"/>'
             f'<path d="M{FX - 84},664 Q{FX - 60},642 {FX - 40},634 L{FX + 36},632 Q{FX},650 {FX - 30},652Z" fill="{col["pasto"]}" opacity=".85"/>')
    tronco, hoja = mezcla(col["roca"], "#5a3a24", .4 * (1 - noche)), mezcla(col["roca"], "#2f8a4c", .75 * (1 - min(1, noche * 2.5)))
    for x, h in ((800, 88), (826, 66)):
        p.append(f'<g transform="translate({x} 688)"><g class="palma"><path d="M0,0 Q-5,{-h / 2} 3,{-h}" stroke="{tronco}" stroke-width="5" fill="none"/>'
                 + "".join(f'<path d="M3,{-h} q{dx * .5:.0f},{dy - 12} {dx},{dy}" stroke="{hoja}" stroke-width="4" fill="none" stroke-linecap="round"/>' for dx, dy in ((-26, 6), (-20, -8), (22, -8), (28, 6), (4, 14), (-10, 14))) + "</g></g>")
    if moja:
        p.append(lluvia(clase, noche))
    p.append(ola(730, mezcla(col["a4"], MAR0, .5), alto, 8, .85, 12) + ola(752, MAR0, alto, 7, 1, 9))

    return svg(alto + BAJA, f'<rect width="{W}" height="{HZ + BAJA + 2}" fill="url(#cielo)"/><g opacity="{(0 if tapado else 1) * max(0, noche - .1) / .9:.2f}">'
               + estrellas("ocaso", 4, 4, W - 4, 130 + 220 * noche, round(45 + 95 * noche), .8, ((20, 20, 480, 116),)) + "</g>"
               + f'<g transform="translate(0 {BAJA})">{"".join(p)}</g>' + letrero(encendido, ultimo, d, texto),
               vertical("cielo", (0, CIELO4), (.34, col["c1"]), (.60, col["c2"]), (.80, col["c3"]), (.93, col["c4"]), (1, col["c5"]))
               + vertical("agua", (0, col["a1"]), (.14, col["a2"]), (.42, col["a3"]), (.75, col["a4"]), (1, MAR0))
               + vertical("sol", "#fffbe0", mezcla("#fff6c8", "#ffd65c", .7), mezcla("#ffe9a0", "#ff9a45", 1 if avance is not None and not .12 < avance < .88 else .1))
               + halo("solh", "#ffd98a", .8) + halo("lunah", "#cfdcff", .5) + halo("lampara", "#fff6c8", .95)
               + vertical("volcan", col["v1"], col["v2"], col["v3"])
               + '<linearGradient id="hazR"><stop offset="0" stop-color="#fff6c8" stop-opacity=".8"/><stop offset="1" stop-color="#ffe08a" stop-opacity="0"/></linearGradient>'
               + '<linearGradient id="hazL" x1="1" x2="0"><stop offset="0" stop-color="#fff6c8" stop-opacity=".8"/><stop offset="1" stop-color="#ffe08a" stop-opacity="0"/></linearGradient>',
               CSS + f".haz{{transform-origin:{FX}px {LAMPARA}px}}.b0,.b1,.b2{{transform-origin:{rx or 0:.0f}px 0}}",
               f"Managua {momento(d)}, {texto}: el Momotombo y un faro que se enciende cuando subo código")


CSS = ("@keyframes giro{0%,100%{transform:scaleX(1)}50%{transform:scaleX(-1)}}.haz{animation:giro 8s ease-in-out infinite}"
       "@keyframes ola{to{transform:translateX(160px)}}.ola{animation:ola linear infinite}"
       "@keyframes br{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.72)}}.b0,.b1,.b2{animation:br 3s ease-in-out infinite}.b1{animation-duration:4.2s}.b2{animation-duration:2.4s}"
       "@keyframes nube{0%,100%{transform:translateX(-16px)}50%{transform:translateX(16px)}}.nube{animation:nube ease-in-out infinite}"
       "@keyframes humo{0%{transform:translate(0,8px);opacity:0}40%{opacity:1}100%{transform:translate(20px,-18px);opacity:0}}.humo{animation:humo 7s ease-out infinite}"
       "@keyframes pulso{0%,100%{opacity:.6}50%{opacity:1}}.pulso{animation:pulso 3s ease-in-out infinite}.ave{animation:flota 4s ease-in-out infinite}"
       "@keyframes palma{0%,100%{transform:rotate(-1.5deg)}50%{transform:rotate(2deg)}}.palma{animation:palma 5s ease-in-out infinite}"
       "@keyframes gota{from{transform:translate(0,0);opacity:.9}85%{opacity:.9}to{transform:translate(-56px,206px);opacity:0}}.gota{animation:gota linear infinite}"
       "@keyframes aro{from{transform:scale(.2);opacity:.9}to{transform:scale(1.5);opacity:0}}.aro{transform-box:fill-box;transform-origin:center;animation:aro 1.6s ease-out infinite}"
       "@keyframes rel{0%,91%,100%{opacity:0}92%,94%{opacity:1}97%{opacity:.3}}.relampago{opacity:0;animation:rel 9s linear infinite}"
       "@keyframes des{0%,91%,100%{opacity:0}93%{opacity:.16}}.destello{opacity:0;animation:des 9s linear infinite}"
       "@keyframes cohete{0%{transform:translateY(var(--d));opacity:0}3%{opacity:1}25%{transform:translateY(0);opacity:.9}27%,100%{transform:translateY(0);opacity:0}}.cohete{animation:cohete linear infinite}"
       "@keyframes estalla{0%,25%{transform:scale(.04);opacity:0}27%{opacity:1}52%{transform:scale(1);opacity:1}72%{opacity:.9}94%,100%{transform:translateY(12px) scale(1.06);opacity:0}}.estalla{animation:estalla ease-out infinite}"
       "@keyframes brilla{0%,26%{opacity:0}34%{opacity:.5}88%,100%{opacity:0}}.brilla{opacity:0;animation:brilla ease-out infinite}")


def momento(d):
    """Sin la hora exacta: la imagen se renueva cada hora y un reloj atrasado se vería mal."""
    t, s, p = d["ahora"], d["salida"], d["puesta"]
    m = lambda x: x.total_seconds() / 60
    if -40 <= m(t - s) <= 50:
        return "al amanecer"
    if -50 <= m(t - p) <= 40:
        return "al atardecer"
    return "de día" if s < t < p else "de noche"


def letrero(encendido, ultimo, d, texto):
    grados = f"{d['temp']} °C, " if d["temp"] is not None else ""
    faro = "El faro está encendido porque subí código en las últimas 24 horas." if encendido else f"El faro está apagado. Mi último push fue {ultimo}."
    return titulo(f"Managua {momento(d)}") + T(28, 72, f"{grados}{texto}", 15, TEXTO) + T(28, 96, faro, 13, TENUE)
