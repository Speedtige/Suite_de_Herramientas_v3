
# -*- coding: utf-8 -*-
"""Ficha completa de una herramienta, con descargas."""
import os, sys

from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTextEdit, QMessageBox, QProgressBar, QFileDialog, QApplication)

from . import lanzador, descargas

from .Image_Viewer import Image_Viuwer

Deralles_Soft = "Pulsa las Teclas Combinadas de CTRL + O"
Complemento = "O pulsa el Btn. \"Acerca de\". (Las Teclas de Atajo.)↔️[ ↘️ ]"

class DialogoDetalle(QDialog):
    def __init__(self, herramienta, path_im, parent=None):
        super().__init__(parent)
        self.h = herramienta
        self.i = path_im
        # Para mantener todas las Imagenes en una Lista desde Carpeta Raiz.
        self.path_image_soft = ""

        self.setWindowTitle(f"Ficha — {herramienta.nombre}")
        self.setMinimumSize(700, 625)
        self._construir()

    # --------------------------------------------------------------- UI
    def _construir(self):
        raiz = QVBoxLayout(self)
        raiz.setSpacing(10)

        t = QLabel(self.h.nombre.upper())
        t.setObjectName("cabecera_titulo")
        sub = QLabel(self.h.descripcion or "(sin descripción)")
        sub.setObjectName("cabecera_sub")
        sub.setWordWrap(True)
        raiz.addWidget(t)
        raiz.addWidget(sub)

        ficha = QTextEdit()
        ficha.setObjectName("ficha")
        ficha.setReadOnly(True)
        ficha.setHtml(self._html())
        raiz.addWidget(ficha, 1)

        self.barra = QProgressBar()
        self.barra.setRange(0, 100)
        self.barra.hide()
        raiz.addWidget(self.barra)

        self.lbl_estado = QLabel("")
        self.lbl_estado.setObjectName("cabecera_sub")
        raiz.addWidget(self.lbl_estado)

        barra = QHBoxLayout()
        b_gh = QPushButton("Abrir en GitHub")
        b_gh.setObjectName("btn_principal")
        b_gh.clicked.connect(self._github)

        b_zip = QPushButton("Descargar ZIP")
        b_zip.clicked.connect(self._descargar_zip)

        self.b_exe = QPushButton("Descargar .exe")
        self.b_exe.setToolTip("Abre el enlace de descarga del ejecutable")
        self.b_exe.clicked.connect(self._descargar_exe)
        self.b_exe.setEnabled(bool(self.h.descarga_exe))

        barra.addWidget(b_gh)
        barra.addWidget(b_zip)
        barra.addWidget(self.b_exe)
        barra.addStretch()        
        
        b_im = QPushButton("Ver Imagen")
        b_im.clicked.connect(self._open_image)
        b_cerrar = QPushButton("Cerrar")
        b_cerrar.clicked.connect(self.reject)

        barra.addWidget(b_im)
        barra.addWidget(b_cerrar)
        raiz.addLayout(barra)

    def _html(self):
        h = self.h

        def lista(xs, vacio="—"):
            return "<br>".join("• " + str(x) for x in xs) if xs else vacio

        atajos = "<br>".join(f"• {k} = {v}" for k, v in h.atajos) or "—"
        descarga = (f'<a href="{h.descarga_exe}">{h.descarga_exe}</a>'
                    if h.descarga_exe else "—")
        
        return f"""
        <div style="line-height:170%">
        <h1 style="color: #00ff88;">ID: <b style="color: #ffff00;">{h.id}</b></h1>
        <br>
        <h2b style="color: #00ff88;">Nombre del SoftWare: <b style="color: #ffff00;">{h.nombre}</b></h2><br>
        <h2b style="color: #00ff88;">Categoría: <b style="color: #ffff00;">{h.categoria}</b></h2><br>
        <h2b style="color: #00ff88;">Versión: <b style="color: #ffff00;">{h.version or '—'}</b></h2><br>
        <h2b style="color: #00ff88;">Licencia: <b style="color: #ffff00;">{h.licencia}</b></h2><br>
        <h2b style="color: #00ff88;">Estado: <b style="color: #ffff00;">{h.estado}</b></h2><br>
        <h2b style="color: #00ff88;">Repositorio: <b style="color: #ffff00;">{h.repo or '—'}</b></h2><br>
        <h2b style="color: #00ff88;">Web: <b style="color: #ffff00;">{h.url or '—'}</b></h2><br>
        <h2b style="color: #00ff88;">Descarga (.exe): <b style="color: #ffff00;">{descarga}</b></h2>
        <br>
        <b>Requisitos</b><br>
        <b style="color: #ff8000;">{lista(h.requisitos)}</b><br>
        <b>Atajos</b><br>
        <b style="color: #ff8000;">{atajos}</b><br>
        <h2b style="color: #b9b900;">Pequeña Descripción, del Soft: <br><b style="color: #c0c0c0;">{h.sobre}</b></h2>
        <h1 style="color: #00ff88;">Para Ver los detalles del Soft: <br><b style="color: #ffff00;">{Deralles_Soft}</b><br><b style="color: #ffff00;">{Complemento}</b></h1>
        """

    # ------------------------------------------------------------ acciones
    def _github(self):
        ok, msg = lanzador.abrir_url(self.h.url)
        if not ok:
            QMessageBox.warning(self, "Error", msg)

    def _descargar_zip(self):
        if not self.h.repo:
            QMessageBox.information(self, "Sin repositorio",
                                    "Esta ficha no tiene repositorio definido.")
            return
        destino, _ = QFileDialog.getSaveFileName(
            self, "Guardar ZIP", f"{self.h.id}.zip", "ZIP (*.zip)")
        if not destino:
            return

        ramas = list(dict.fromkeys([self.h.rama or "main", "main", "master"]))
        for rama in ramas:
            url = descargas.url_zip_github(self.h.repo, rama)
            if self._bajar(url, destino):
                return
        QMessageBox.warning(self, "Error",
                            "No se pudo descargar el ZIP.\n"
                            "Si el repositorio es privado, GitHub pedirá credenciales.")

    def _bajar(self, url, destino):
        self.barra.setValue(0)
        self.barra.show()
        self.lbl_estado.setText("Descargando…")
        QApplication.processEvents()

        def progreso(leido, total):
            if total:
                self.barra.setValue(int(leido * 100 / total))
            QApplication.processEvents()

        ok, msg = descargas.descargar(url, destino, progreso)
        self.barra.hide()
        if ok:
            self.lbl_estado.setText(f"Guardado en: {destino}")
            QMessageBox.information(self, "Listo", f"Descargado:\n{destino}")
        else:
            self.lbl_estado.setText(msg)
        return ok

    def _descargar_exe(self):
        ok, msg = lanzador.abrir_url(self.h.descarga_exe)
        if not ok:
            QMessageBox.warning(self, "Error", msg)
        else:
            self.lbl_estado.setText("Enlace abierto en el navegador.")

    def _open_image(self):
        im = os.listdir(self.i)
        
        for x in im:
            if self.h.nombre in x:
                self.path_image_soft = f"{self.i}{x}"
                print(f"Path Imagen:  {self.path_image_soft}")

        self._open_image_viewer()

    ##====================================================================================
    # ACCIONES
    ##====================================================================================    
    def _open_image_viewer(self):
        '''Abre una imagen con el visor predeterminado de la Aplicación sin Necesitar la del Sistema'''
        try:

            dialog_i = Image_Viuwer(self.h.nombre, self.path_image_soft, self)
            dialog_i.exec_()

        except Exception as e:
            print('Error 8')
            print(e)