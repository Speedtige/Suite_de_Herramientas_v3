
# -*- coding: utf-8 -*-
"""Abrir URLs, carpetas y ejecutables. Cada función devuelve (ok, mensaje)."""
import os
import subprocess
import sys


def abrir_url(url: str):
    if not url:
        return False, "Sin URL."
    try:
        if sys.platform.startswith("win"):
            os.startfile(url)
        elif sys.platform == "darwin":
            subprocess.Popen(["open", url])
        else:
            subprocess.Popen(["xdg-open", url])
        return True, ""
    except Exception as e:
        return False, str(e)


def abrir_carpeta(ruta: str):
    if not ruta or not os.path.isdir(ruta):
        return False, f"No existe la carpeta:\n{ruta}"
    return abrir_url(ruta)


def abrir_ejecutable(ruta: str):
    if not ruta or not os.path.isfile(ruta):
        return False, f"No existe el ejecutable:\n{ruta}"
    try:
        subprocess.Popen([ruta], cwd=os.path.dirname(ruta),
                         creationflags=0x08000000 if sys.platform.startswith("win") else 0)
        return True, ""
    except Exception as e:
        return False, str(e)


def primera_existente(candidatos):
    for c in candidatos or []:
        ruta = os.path.expanduser(c)
        if os.path.exists(ruta):
            return ruta
    return ""