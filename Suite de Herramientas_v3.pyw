
# -*- coding: utf-8 -*-
"""Graper Hub — punto de entrada. Instancia única."""
## Alojado en Mega:  

import os
import sys
import tempfile

from PyQt5.QtCore import QLockFile, Qt
from PyQt5.QtWidgets import QApplication, QMessageBox

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from GraperHub.estilo import ESTILO_PRO
from GraperHub.catalogo import cargar, CatalogoError
from GraperHub.ventana import VentanaHub

APP = "GraperHub"
CANDADO = os.path.join(tempfile.gettempdir(), "graperhub.lock")


def main():
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    app = QApplication(sys.argv)
    app.setApplicationName(APP)

    candado = QLockFile(CANDADO)
    candado.setStaleLockTime(0)
    if not candado.tryLock(150):
        QMessageBox.information(None, APP, "Ya hay un Graper Hub abierto.")
        sys.exit(0)

    try:
        categorias, herramientas = cargar()
    except CatalogoError as e:
        QMessageBox.critical(None, "Catálogo inválido", str(e))
        sys.exit(1)

    app.setStyleSheet(ESTILO_PRO)
    v = VentanaHub(categorias, herramientas)
    v.show()
    codigo = app.exec_()
    candado.unlock()
    sys.exit(codigo)


if __name__ == "__main__":
    main()