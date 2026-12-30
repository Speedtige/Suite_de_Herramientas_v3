

#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
================================================================================
Nombre del Modulo: Image_Viuwer
Desarrollador: Cristian M. Veliz Cano
Versión: 1.2
Descripción: Diálogo Que Muestra las Imagenes en el [resources_rc] y Amplia con CV2
================================================================================
"""

from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QPushButton, QSizePolicy

from PyQt5.QtGui import  QIcon, QPalette, QKeySequence, QPixmap
from PyQt5.QtCore import Qt, QPropertyAnimation, QByteArray, QBuffer, QIODevice

import sys, os
import cv2
import numpy as np
##=========================================================================================
## ➜ Absolute path to resource, works for dev and for pyinstaller
class Path_File_Ico():

    def resource_path(relative_path):
        """Get absolute path to resource, works for dev and for pyinstaller"""
        try:
            #PyInstaller Create a temp folder and stores path in _MEIPASS
            base_path = sys._MEIPASS

        except Exception:
            base_path = os.path.abspath(".")

        return os.path.join(base_path, relative_path)

##=========================================================================================

# ============================================================
# MÉTODO: QByteArray → OpenCV
# ============================================================
def qresource_to_cv2_bytes(resource_path):
    """
    Lee el archivo del QRC como bytes y lo decodifica con OpenCV
    """
    from PyQt5.QtCore import QFile
    
    # Abrir archivo desde el QRC
    file = QFile(resource_path)
    
    if not file.open(QIODevice.ReadOnly):
        raise IOError(f"No se pudo abrir: {resource_path}")
    
    # Leer bytes
    byte_array = file.readAll()
    file.close()
    
    # Convertir a numpy array de bytes
    nparr = np.frombuffer(byte_array, np.uint8)
    
    # Decodificar con OpenCV (como si fuera un archivo en memoria)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    if img is None:
        raise ValueError("OpenCV no pudo decodificar la imagen")
    
    return img

##=========================================================================================

##====================================================================================
# DIÁLOGO DE DEFINICION F1
##====================================================================================
class Image_Viuwer(QDialog):

    def __init__(self, titulo, image, parent=None):
        super().__init__(parent)

        self.setWindowTitle(f"→ {titulo}")
        self.setWindowFlags(self.windowFlags() & ~Qt.WindowContextHelpButtonHint)

        self.Ico_app = Path_File_Ico.resource_path('Ico\\1.png')
        self.setWindowIcon(QIcon(self.Ico_app))

        self.setFixedSize(700, 600)
        self.setModal(True)

        self.image_path = image
        self.titulo = titulo
        self.image_paths_S = []
        self.Indice_Im = 0
        
        self.setStyleSheet("""
            QDialog {
                background-color: #000000;
            }
            QTextEdit {
                background-color: #0a0a0a;
                color: #00c3ff;
                border: 2px solid #00ff41;
                font-family: 'Consolas', monospace;
                font-size: 16px;
            }
            QPushButton {
                background-color: #0d1117;
                color: #00ff41;
                border: 2px solid #00ff41;
                padding: 0px;
                font-weight: bold;
                min-width:1em; padding:3px;
            }
            QPushButton:hover {
                background-color: #00ff41;
                color: #000000;
            }
        """)
        
        layout = QVBoxLayout(self)

        self.label = QLabel()
        #self.label.setFixedWidth(450)
        self.label.setFixedHeight(540)
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("color: #00c3ff; font-size: 18px; font-weight: bold;")
        layout.addWidget(self.label)
        
        self.btn = QPushButton()
        self.btn.setFixedHeight(45)
        self.btn.clicked.connect(self.close)
        layout.addWidget(self.btn)

        self.Viewer_im()

## Metodo para Acortar el Titulo si este fuera muy Largo (Alternativo)
    def acortando_title(self, text, length=60):

        name, ext = os.path.splitext(text)

        if text:

            if len(text) <= length:
                return text

            else:
                return f"{' '.join(text[:length+1].split(' ')[0:-1])} ....{ext}"

## Metodo para Colocar en el Titulo Lo Que Deseemos que Hira, en este Caso el Titulo del Video
    def Actualizando_Title(self):

        if self.image_path == "":
            pass

        else:

            title = Image_Viuwer.acortando_title(self, self.titulo)
            print(title)

            self.btn.setText(f"{title}")

    def Viewer_im(self):
        """Abre una imagen con el visor predeterminado del sistema [QPixmap]"""
        
        if sys.platform == 'win32':

            self.Actualizando_Title()            

            pix = QPixmap(self.image_path).scaled(600, 650, Qt.KeepAspectRatio)
            self.label.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Ignored)
            self.label.setStyleSheet("""QLabel{background:black; border:1px solid #80ff00;}""")
            self.label.setPixmap(pix)
            self.label.setScaledContents(True)

            # Click para abrir
            self.label.mousePressEvent = lambda e, path=self.image_path: self._open_image_CV2(path)

        else:
            import subprocess
            subprocess.call(['xdg-open', image_path])

        ##==========================================================================
        ##==========================================================================

    def _open_image_CV2(self, image_path):
        """Abre una imagen con CV2 desde el QRC"""
        print(image_path)
        
        if sys.platform == 'win32':

            try:
                fpath, fname = os.path.split(image_path)
                
                if fname.lower().endswith((".gif", ".GIF")):
                    return
                
                # Desde QRC → OpenCV (ya es array numpy)
                image = qresource_to_cv2_bytes(image_path)
                
                # Verificar que cargó bien
                if image is None or image.size == 0:
                    ## raise ValueError("La imagen no se pudo cargar desde el recurso")
                    self.mostrar_error("Error al Cargar", f"La imagen no se pudo cargar desde el recurso\n\nMuchas por su Comprención Gracias...")
                
                print(f"Imagen cargada: {image.shape}")
                
                # Mostrar en CV2
                cv2.namedWindow(f"{self.titulo}", cv2.WINDOW_NORMAL)
                cv2.imshow(f"{self.titulo}", image)
                cv2.waitKey(0)

                if cv2.waitKey(1) == ord("s"):
                	save_img = Image_Viuwer.Pic_Photo(self)
                	cv2.imwrite(save_img, image)
                	self.mostrar_info("Aviso", f"Se ha Guardado con Exito la Imagen en:\n{save_img}\n\nMuchas por Gracias...")
        
                # Cierra el Visor de CV2
                cv2.destroyAllWindows()
                cv2.waitKey(1)  # Flush de eventos

            except Exception as e:
                print(e)

                self.mostrar_error("Error al Cargar", f"No se pudo cargar:\n{e}\n\nMuchas por su Comprención Gracias...")

        else:
            import subprocess
            subprocess.call(['xdg-open', image_path])

    def Pic_Photo(self, e):

    	self.mostrar_info('Guardar Como', 'Procede a Indicar Donde se Guardara el \
Archivo con que Nombre y Extención.\nMuchas Gracias...')

    	path_salida, _ = QFileDialog.getSaveFileName(self, "Guardar como", "",(
		    "PNG(* .png) ;; JPG(* .jpg) ;; ICO(* .ico) ;; BMP(* .bmp) ;; All Files(*.*)"))

    	return path_salida

        ##==========================================================================
        ##==========================================================================


    # =========================
    # MENSAJE ERROR
    # =========================
    def mostrar_error(self, titulo, mensaje):
        """Muestra un QMessageBox con colores legibles"""
        msg = QMessageBox(self)
        msg.setWindowTitle(titulo)
        msg.setText(mensaje)
        msg.setIcon(QMessageBox.Critical)
        
        # Forzar estilo claro para el mensaje de error
        msg.setStyleSheet("""
            QMessageBox {
                background-color: #2a2a2a;
                color: #ffffff;
            }
            QMessageBox QLabel {
                color: #ff6b6b;
                font-size: 14px;
            }
            QPushButton {
                background-color: #404040;
                color: #ffffff;
                border: 1px solid #ff6b6b;
                padding: 5px 15px;
            }
            QPushButton:hover {
                background-color: #ff6b6b;
                color: #000000;
            }
        """)
        
        msg.exec_()

    # =========================
    # MENSAJE INFORMACIÓN
    # =========================
    def mostrar_info(self, titulo, mensaje):
    	"""Muestra un QMessageBox con colores legibles"""
    	msg = QMessageBox(self)
    	msg.setWindowTitle(titulo)
    	msg.setText(mensaje)
        
        # Forzar estilo claro para el mensaje de error
    	msg.setStyleSheet("""
            QMessageBox {
                background-color: #2a2a2a;
                color: #ffffff;
            }
            QMessageBox QLabel {
                color: #ff6b6b;
                font-size: 14px;
            }
            QPushButton {
                background-color: #404040;
                color: #ffffff;
                border: 1px solid #ff6b6b;
                padding: 5px 15px;
            }
            QPushButton:hover {
                background-color: #ff6b6b;
                color: #000000;
            }
        """)

    	msg.exec_()

    # Y úsalo así:
    # self.mostrar_error("Error al Cargar", f"No se pudo cargar:\n{e}")