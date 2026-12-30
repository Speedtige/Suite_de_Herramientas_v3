
# -*- coding: utf-8 -*-
"""Carga y VALIDA el manifiesto. Si algo está mal, lo dice claro."""
import json
import os
import sys

from .modelo import Categoria, Herramienta


class CatalogoError(Exception):
    pass


def _ruta_manifiesto() -> str:
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, "manifiesto", "herramientas.json")
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(raiz, "manifiesto", "herramientas.json")


def cargar(ruta: str = None):
    """Devuelve (categorias, herramientas). Lanza CatalogoError si algo falla."""
    ruta = ruta or _ruta_manifiesto()
    if not os.path.isfile(ruta):
        raise CatalogoError(f"No encuentro el manifiesto:\n{ruta}")

    try:
        with open(ruta, "r", encoding="utf-8") as f:
            datos = json.load(f)
    except (OSError, ValueError) as e:
        raise CatalogoError(f"Manifiesto ilegible:\n{e}")

    problemas = []

    categorias = []
    for c in datos.get("categorias", []):
        if not c.get("id") or not c.get("nombre"):
            problemas.append(f"Categoría sin id o nombre: {c}")
            continue
        categorias.append(Categoria(id=c["id"], nombre=c["nombre"],
                                    descripcion=c.get("descripcion", "")))

    ids_cat = {c.id for c in categorias}
    if not ids_cat:
        problemas.append("No hay ninguna categoría definida.")

    herramientas = []
    vistos = set()
    for h in datos.get("herramientas", []):
        hid = h.get("id", "")
        if not hid:
            problemas.append(f"Herramienta sin 'id': {h.get('nombre', '?')}")
            continue
        if hid in vistos:
            problemas.append(f"'id' duplicado: {hid}")
            continue
        if h.get("categoria") not in ids_cat:
            problemas.append(f"'{hid}': categoría desconocida '{h.get('categoria')}'")
            continue
        if not h.get("nombre"):
            problemas.append(f"'{hid}': sin nombre")
            continue
        vistos.add(hid)
        herramientas.append(Herramienta.desde_dict(h))

    if problemas:
        raise CatalogoError("Manifiesto con problemas:\n\n" + "\n".join("• " + p for p in problemas))

    herramientas.sort(key=lambda x: (x.categoria, x.nombre.lower()))
    return categorias, herramientas


def validar_desde_consola():
    try:
        cat, her = cargar()
    except CatalogoError as e:
        print(f"ERROR {e}")
        return 1
    print(f"OK  Manifiesto correcto: {len(cat)} categorías, {len(her)} herramientas.")
    for c in cat:
        n = sum(1 for h in her if h.categoria == c.id)
        print(f"   · {c.nombre}: {n}")
    return 0

def resumen_validacion():
    """Devuelve (ok, texto) sin imprimir nada. Para usar desde la interfaz."""
    try:
        cat, her = cargar()
    except CatalogoError as e:
        return False, str(e)

    lineas = [f"Manifiesto correcto: {len(cat)} categorías, {len(her)} herramientas.", ""]
    for c in cat:
        n = sum(1 for h in her if h.categoria == c.id)
        lineas.append(f"· {c.nombre}: {n}")
    return True, "\n".join(lineas)

if __name__ == "__main__":
    sys.exit(validar_desde_consola())