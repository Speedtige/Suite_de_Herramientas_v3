
# -*- coding: utf-8 -*-
"""Acerca del desarrollador y del proyecto."""
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTextEdit, QTextBrowser,
    QTextEdit, QApplication)

from . import lanzador

ALIAS = "Speedtige"
AUTOR = "Cristian M. Veliz Cano"
GITHUB = "https://github.com/Speedtige"
CORREO = "cristianvel2015mvc@gmail.com"
WHATSAPP = "(+502) 4833-7746"


class DialogoAcerca(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Acerca del desarrollador")
        self.setMinimumSize(580, 520)
        self._construir()

    def _construir(self):
        raiz = QVBoxLayout(self)
        raiz.setSpacing(10)

        t = QLabel("GRAPER HUB")
        t.setObjectName("cabecera_titulo")
        st = QLabel("Herramientas libres para crear, aprender, proteger y compartir.")
        st.setObjectName("cabecera_sub")
        st.setWordWrap(True)
        raiz.addWidget(t)
        raiz.addWidget(st)

        ficha = QTextBrowser()
        ficha.setObjectName("ficha")
        ficha.setOpenExternalLinks(True)
        ficha.setHtml(self._html())
        raiz.addWidget(ficha, 1)

        barra = QHBoxLayout()
        b_gh = QPushButton("Abrir GitHub")
        b_gh.setObjectName("btn_principal")
        b_gh.clicked.connect(lambda: lanzador.abrir_url(GITHUB))
        b_correo = QPushButton("Copiar correo")
        b_correo.clicked.connect(lambda: self._copiar(CORREO, "correo"))
        b_wsp = QPushButton("Copiar WhatsApp")
        b_wsp.clicked.connect(lambda: self._copiar(WHATSAPP, "WhatsApp"))
        barra.addWidget(b_gh)
        barra.addWidget(b_correo)
        barra.addWidget(b_wsp)
        barra.addStretch()
        b_cerrar = QPushButton("Cerrar")
        b_cerrar.clicked.connect(self.reject)
        barra.addWidget(b_cerrar)
        raiz.addLayout(barra)

        self.lbl_estado = QLabel("")
        self.lbl_estado.setObjectName("cabecera_sub")
        raiz.addWidget(self.lbl_estado)

    def _html(self):
        return f"""
        <div style="line-height:170%">
        <h1 style="color: #00ff88;">🎯  DESARROLLADOR:  →   <b style="color: #ffff00;">{AUTOR}</b></h1>
        <b style="color: #00ff88;">🐙  ALIAS:</b>  →   <b style="color: #8080ff;">{ALIAS}</b><br>        
        <b style="color: #00ff88;">🔗  GITHUB</b>  →  <a href="{GITHUB}">{GITHUB}</a><br>
        <b style="color: #00ff88;">📍  CORREO</b>  →  <a href="mailto:{CORREO}">{CORREO}</a><br>
        <b style="color: #00ff88;">💬  WHATSAPP (solo texto)</b>  →   <b style="color: #6666ff;">{WHATSAPP}</b>
        </div>
        <h1 style="color: #ffff00;">🔒 Sobre este proyecto:</h1>
        <h2 style="color: #0000ff;">💻 Teclas de Atajo:</h2>
        <hr>
        <b style="color: #ffff00;">## ➜ </b> <b style="color: #00ffff;">•</b> <b style="color: #ff0080;">("F1")</b> <b style="color: #ffffff;">⇔</b> <b style="color: #ffff00;"> Mostrar la Información Sobre el Desarrollador</b>
        <hr>
        <b style="color: #ffff00;">## ➜ </b> <b style="color: #00ffff;">•</b> <b style="color: #ff0080;">("Ctrl+P")</b> <b style="color: #ffffff;">⇔</b> <b style="color: #ffff00;"> Mostrar / Ocultar Panel Izquierdo (Categorías)</b>
        <hr>
        <b style="color: #ffff00;">## ➜ </b> <b style="color: #00ffff;">•</b> <b style="color: #ff0080;">("Ctrl+O")</b> <b style="color: #ffffff;">⇔</b> <b style="color: #ffff00;"> Mostrar / Ocultar Panel Derecho (Inspector)</b>
        <div style="line-height:160%">
        <h3 style="color: #c0c0c0;">Catálogo curado de herramientas libres. Todo funciona en local,
        sin telemetría y sin servidor central: cada herramienta es
        independiente y este Hub solo las reúne.</h3>
        <h2 style="color: #00ff88;">Versión:<b style="color: #ffffff;"> ↔ <b style="color: #408080;"> 1.2</b></b></h2>
        <h2 style="color: #00ff88;">Lenguaje:<b style="color: #ffffff;"> ↔ <b style="color: #408080;"> Python 3.8 + PyQt5<b></b></h2>
        <h1 style="color: #00ff88;">Licencia:<b style="color: #ffffff;"> ↔ <b style="color: #408080;">MIT License </b></b></h1>
        <hr>
        <b style="color: #ff8000;">Copyright (c) 2026 Cristian M. Veliz Cano</b><hr>
        <h2 style="color: #ffff80;">Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.</h2>
        <h1 style="color: #00ff88;">Filosofía:<h2 style="color: #caca00;">Local, transparente, sin dependencias raras.</h2></h1>
        <h1 style="color: #a851ff;"><i>Si algún proyecto le es Útil, se agradece una estrella en GitHub Gracias, por sú Apollo.</i></h1>
        </div>
        """

    def _copiar(self, texto, etiqueta):
        QApplication.clipboard().setText(texto)
        self.lbl_estado.setText(f"{etiqueta} copiado al portapapeles.")

    def _enlace(self, url):
        lanzador.abrir_url(url.toString())