
# -*- coding: utf-8 -*-
"""Descargas HTTP sencillas, con progreso."""
import ssl
import urllib.error
import urllib.request


def _contexto():
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        return ssl.create_default_context()


def descargar(url, destino, progreso=None, timeout=60):
    """Descarga url -> destino. progreso(leido, total). Devuelve (ok, mensaje)."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "GraperHub"})
        with urllib.request.urlopen(req, timeout=timeout, context=_contexto()) as r:
            total = int(r.headers.get("Content-Length", 0) or 0)
            leido = 0
            with open(destino, "wb") as f:
                while True:
                    trozo = r.read(65536)
                    if not trozo:
                        break
                    f.write(trozo)
                    leido += len(trozo)
                    if progreso:
                        progreso(leido, total)
        return True, ""
    except urllib.error.HTTPError as e:
        return False, f"El servidor respondió {e.code}."
    except Exception as e:
        return False, str(e)


def url_zip_github(repo, rama="main"):
    return f"https://github.com/{repo}/archive/refs/heads/{rama}.zip"