
# -*- coding: utf-8 -*-
"""Genera encabezados.json a partir de herramientas.json (no pisa los existentes)."""
import json, os

MANIFIESTO = "herramientas.json"
SALIDA = "encabezados.json"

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

    datos = {}
    if os.path.exists(SALIDA):
        with open(SALIDA, "r", encoding="utf-8") as f:
            datos = json.load(f)

    creados = 0
    for h in manifiesto.get("herramientas", []):
        clave = h.get("id")
        if not clave or clave in datos:
            continue
        datos[clave] = PLANTILLA.format(
            nombre=h.get("nombre", clave),
            version=h.get("version", "—"),
            licencia=h.get("licencia", "MIT"),
            repo=h.get("repo", "—"),
            descripcion=h.get("descripcion", ""),
            descarga=h.get("descarga_exe", "—"),
        )
        creados += 1

    with open(SALIDA, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)

    print(f"Listo. {creados} encabezados nuevos. Total: {len(datos)}")

if __name__ == "__main__":
    main()