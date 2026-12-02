"""Registra una firma en el muro de visitantes: guarda el nombre de usuario de GitHub y la fecha
en firmas.json (una entrada por persona; si firma otra vez, se actualiza).

En el Action lee el issue del evento (GITHUB_EVENT_PATH). Para probar a mano: --usuario LOGIN.
Solo usa la librería estándar.

Uso:
    python firmar.py firmas.json                 # desde el Action, con el issue del evento
    python firmar.py firmas.json --usuario octocat
"""

import argparse
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path


def main():
    p = argparse.ArgumentParser()
    p.add_argument("firmas")
    p.add_argument("--usuario", help="firmar a mano con este usuario (para probar)")
    a = p.parse_args()

    if a.usuario:
        usuario = a.usuario
        fecha = datetime.now(timezone.utc).isoformat(timespec="seconds")
    else:
        evento = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
        usuario = evento["issue"]["user"]["login"]
        fecha = evento["issue"]["created_at"]
    # Los nombres de GitHub solo llevan letras, números y guiones (y [bot] en las apps).
    if not re.fullmatch(r"[A-Za-z0-9-]{1,39}(\[bot\])?", usuario):
        raise SystemExit(f"Usuario raro, no se firma: {usuario!r}")

    entrada = {"usuario": usuario, "fecha": fecha}

    ruta = Path(a.firmas)
    firmas = json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else []
    firmas = [f for f in firmas if f["usuario"].lower() != usuario.lower()] + [entrada]
    firmas.sort(key=lambda f: f["fecha"])
    ruta.write_text(json.dumps(firmas, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"firmó {usuario} ({len(firmas)} {'firma' if len(firmas) == 1 else 'firmas'})")


if __name__ == "__main__":
    main()
