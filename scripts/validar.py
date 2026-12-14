"""Valida data/sentencias.json: campos obligatorios, fechas y enlaces oficiales."""
import json
import re
import sys
from pathlib import Path

CAMPOS = ["id", "tipo", "accion", "fecha", "temas", "normas", "regla", "enlace", "verificado"]
datos = json.loads((Path(__file__).parent.parent / "data" / "sentencias.json").read_text(encoding="utf-8"))
errores = []
vistos = set()
for s in datos["sentencias"]:
    for c in CAMPOS:
        if not s.get(c):
            errores.append(f"{s.get('id', '?')}: falta {c}")
    if s.get("id") in vistos:
        errores.append(f"{s['id']}: duplicado")
    vistos.add(s.get("id"))
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s.get("fecha", "")):
        errores.append(f"{s.get('id')}: fecha no es AAAA-MM-DD")
    if not str(s.get("enlace", "")).startswith("https://esacc.corteconstitucional.gob.ec/"):
        errores.append(f"{s.get('id')}: el enlace no es el sistema oficial de la Corte")
print(f"{len(datos['sentencias'])} decisiones revisadas")
if errores:
    print("\n".join(errores))
    sys.exit(1)
print("Todo correcto")
