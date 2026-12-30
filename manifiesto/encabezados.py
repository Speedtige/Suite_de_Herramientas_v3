# -*- coding: utf-8 -*-
"""Crea la carpeta encabezados/ con un .txt por cada herramienta (no pisa los existentes)."""
import json, os

MANIFIESTO = "herramientas.json"
CARPETA = "encabezados"

PLANTILLA = """━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
              📦 {nombre}
          🔒 Modo Ético-Edition
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Desarrollado por: 👉 Cristian M. Veliz Cano
Versión: {version}
Lenguaje: Python 3.8+
Interfaz: PyQt5
Licencia: {licencia}
Tipo: Open-Source · Herramienta de escritorio

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
            ⚙️ ¿QUÉ ES {nombre}?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{descripcion}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
              ⌨️ TECLAS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⌨️ F1  = Información
⌨️ ESC = Cerrar

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        © 2026 Cristian M. Veliz Cano
             Open-Source • MIT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📌 → {nombre} · 🔒 Modo Ético-Edition
🎯 → {descripcion}
🔗 → github.com/{repo}
📥 → {descarga}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

def main():
    if not os.path.exists(MANIFIESTO):
        print("No encuentro", MANIFIESTO, "en", os.getcwd())
        return

    with open(MANIFIESTO, "r", encoding="utf-8") as f:
        manifiesto = json.load(f)

    os.makedirs(CARPETA, exist_ok=True)
    creados = 0

    for h in manifiesto.get("herramientas", []):
        clave = h.get("id")
        if not clave:
            continue
        ruta = os.path.join(CARPETA, clave + ".txt")
        if os.path.exists(ruta):
            continue
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(PLANTILLA.format(
                nombre=h.get("nombre", clave),
                version=h.get("version", "—"),
                licencia=h.get("licencia", "MIT"),
                repo=h.get("repo", "—"),
                descripcion=h.get("descripcion", ""),
                descarga=h.get("descarga_exe", "—"),
            ))
        creados += 1

    print(f"Listo. {creados} archivos creados en {CARPETA}/")

if __name__ == "__main__":
    main()