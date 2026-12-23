"""Dibuja el paisaje del perfil: baja del espacio al fondo del mar en imágenes que se ven como una sola.

Los datos salen de los generadores que ya tenía el perfil (constelación, acuario, neofetch, lenguajes, faro y muro);
el dibujo está en espacio.py y mar.py, y lo común (paleta, fuente, estrellas) en base.py.
El casete de Spotify no se genera aquí: lo sirve el Worker con forma=mar.
Solo usa la librería estándar.

Uso:
    GH_TOKEN=... python construir.py uxvcharlie --kernel "Linux 7.3.9-arch1-1" -o salida/
"""

import argparse
import importlib.util
import json
import os
from pathlib import Path

import espacio
import mar
from base import REPO

SCRIPTS = REPO / ".github/scripts"


def cargar(ruta: str):
    """Importa un generador por su ruta (varios se llaman parecido y viven en carpetas distintas)."""
    spec = importlib.util.spec_from_file_location(Path(ruta).stem + "_datos", SCRIPTS / ruta)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def calendario(usuario: str, token: str) -> dict:
    return cargar("constelacion/constelacion.py").graphql(f'''{{ user(login: "{usuario}") {{ contributionsCollection {{
        contributionCalendar {{ totalContributions
          weeks {{ contributionDays {{ weekday contributionCount contributionLevel }} }} }} }} }} }}''',
        token)["user"]["contributionsCollection"]["contributionCalendar"]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("usuario")
    p.add_argument("--kernel", default="Linux 7.3.9-arch1-1")
    p.add_argument("-o", "--salida", default=".")
    a = p.parse_args()
    token = os.environ["GH_TOKEN"]
    # El faro cuenta también los pushes privados si hay un token personal; si no, usa el del Action.
    encendido, ultimo = cargar("faro/faro.py").estado_push(a.usuario, os.environ.get("GH_TOKEN_FARO") or token)

    muro = cargar("visitantes/muro.py")
    firmas = json.loads((SCRIPTS / "visitantes/firmas.json").read_text(encoding="utf-8"))
    recientes = sorted(firmas, key=lambda f: f["fecha"], reverse=True)[:5]
    for f in recientes:
        f["avatar"] = muro.bajar_avatar(f["usuario"])

    escenas = {
        "nombre": espacio.nombre(),
        "stack": espacio.stack(),
        "robosim-3d": espacio.robosim(),
        **{c[0]: espacio.chico(i) for i, c in enumerate(espacio.CHICOS)},
        "constelacion": espacio.constelacion(cargar("constelacion/constelacion.py").repos(a.usuario, token)),
        "nave": espacio.nave(calendario(a.usuario, token)),
        "orbita": espacio.orbita(),
        "atardecer": mar.atardecer(cargar("neofetch/tarjeta.py").datos_github(a.usuario, token), a.kernel, encendido, ultimo),
        "lenguajes": mar.lenguajes(cargar("lenguajes/lenguajes.py").lenguajes(a.usuario, token)),
        "visitantes": mar.visitantes(firmas),
        "acuario": mar.acuario(cargar("acuario/acuario.py").repos(a.usuario, token)),
    }
    salida = Path(a.salida)
    salida.mkdir(parents=True, exist_ok=True)
    for nombre, dibujo in escenas.items():
        (salida / f"paisaje-{nombre}.svg").write_text(dibujo, encoding="utf-8")
    print(f"{len(escenas)} escenas, faro {'encendido' if encendido else 'apagado'} ({ultimo})")


if __name__ == "__main__":
    main()
