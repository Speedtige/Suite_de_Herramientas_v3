
# -*- coding: utf-8 -*-
"""Ventana principal: categorías + buscador + rejilla de tarjetas."""
import sys, os, json

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QKeySequence, QIcon, QFont
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QMessageBox, QShortcut,
    QListWidget, QListWidgetItem, QScrollArea, QGridLayout, QPushButton, QDialog, QTextEdit, QSizePolicy,
    QPlainTextEdit)

from .tarjeta import TarjetaHerramienta
from .dialogo_detalle import DialogoDetalle
from .dialogo_acerca import DialogoAcerca

# =============================================================================
# UTILIDAD PARA RUTAS (Desarrollo y Ejecutable)
# =============================================================================

class Path_Assets:
    @staticmethod
    def resource_path(relative_path):
        """Obtiene la ruta absoluta, funciona en desarrollo y en PyInstaller"""
        if hasattr(sys, '_MEIPASS'):
            # Estamos en el ejecutable compilado
            return os.path.join(sys._MEIPASS, relative_path)
        # Estamos en desarrollo
        return os.path.join(os.path.abspath("."), relative_path)

    ##=========================================================
    ##=========================================================

    ##(Dir. Raiz.)
    ## Solamente para obtener el Directorio donde se encuentra Ejecutandose la app.
    def resource_path_app():    ## Forma #2

        try:
            path_app = getattr(sys, "_MEIPASS", os.path.abspath(os.path.dirname(__file__)))

        except Exception as e:
            print(e)

        except IOError as error:
            print( error )

        return path_app

# =============================================================================
COLS = 4                    # respaldo cuando aún no hay ancho calculable
MAX_COLS_REJILLA = 16       # columnas a las que se les resetea el stretch
ANCHO_TARJETA = 230         # ancho cómodo de una tarjeta
ANCHO_PANEL_DER = 250       # ancho del inspector
ANCHO_PANEL_IZQ = 190       # ancho del panel de categorías

ARCHIVO_ENCABEZADOS = "encabezados.json"
CARPETA_ENCABEZADOS = "encabezados"

class VentanaHub(QWidget):
    def __init__(self, categorias, herramientas):
        super().__init__()
        self.categorias = categorias
        self.herramientas = herramientas
        self.filtro_cat = None

        # Estado real de los paneles (independiente de isVisible)
        self.panel_izq_visible = True
        self.panel_der_visible = False

        # Para mantener todas las Imagenes en una Lista desde Carpeta Raiz.
        self.image_paths = ""

        # Encabezados descriptivos (JSON + carpeta .txt)
        self.encabezados = self._cargar_encabezados()

        self.setWindowTitle("Graper Hub — Centro de Herramientas Open-Source")
        ### self.resize(1080, 740)
        self.center_on_screen()

        # Icono
        icon_path = Path_Assets.resource_path("Ico\\Ico.ico")
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))
        self._construir()
        self._repintar()
        self.cargar_imagenes()

    # ------------------------------------------------------------------ UI
    def _construir(self):
        raiz = QVBoxLayout(self)
        raiz.setSpacing(10)

        t = QLabel("GRAPER HUB")
        t.setObjectName("cabecera_titulo")
        st = QLabel("Herramientas libres para crear, aprender, proteger y compartir.")
        st.setObjectName("cabecera_sub")
        raiz.addWidget(t)
        raiz.addWidget(st)

        buscador = QHBoxLayout()
        buscador.addWidget(QLabel("Buscar:"))
        self.in_buscar = QLineEdit()
        self.in_buscar.setPlaceholderText("nombre, descripción o repositorio…")
        self.in_buscar.textChanged.connect(self._repintar)
        buscador.addWidget(self.in_buscar, 1)
        raiz.addLayout(buscador)

        cuerpo = QHBoxLayout()

        self.lista_cat = QListWidget()
        self.lista_cat.setFixedWidth(ANCHO_PANEL_IZQ)
        self.lista_cat.currentRowChanged.connect(self._cambio_categoria)
        cuerpo.addWidget(self.lista_cat)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.lienzo = QWidget()
        self.rejilla = QGridLayout(self.lienzo)
        self.rejilla.setSpacing(10)
        self.rejilla.setAlignment(Qt.AlignTop)
        self.scroll.setWidget(self.lienzo)
        cuerpo.addWidget(self.scroll, 1)

        # ==================================================
        # PANEL DERECHO → INSPECTOR DE DETALLES
        # ==================================================
        self.right_panel = QWidget()
        self.right_panel.setFixedWidth(ANCHO_PANEL_DER)

        rd = QVBoxLayout(self.right_panel)
        rd.setContentsMargins(10, 0, 0, 0)
        rd.setSpacing(8)

        self.lbl_rd_titulo = QLabel("DETALLE")
        self.lbl_rd_titulo.setObjectName("cabecera_sub")

        self.lbl_rd_nombre = QLabel("—")
        self.lbl_rd_nombre.setWordWrap(True)

        self.lbl_rd_desc = QLabel("Pulse una tarjeta para inspeccionarla aquí.")
        self.lbl_rd_desc.setWordWrap(True)
        self.lbl_rd_desc.setObjectName("pie")

        self.lbl_rd_meta = QLabel("")
        self.lbl_rd_meta.setWordWrap(True)
        self.lbl_rd_meta.setObjectName("pie")

        # ----------------------------------------------
        # ENCABEZADO DESCRIPTIVO (texto monoespaciado)
        # ----------------------------------------------
        self.lbl_rd_enc = QLabel("ENCABEZADO")
        self.lbl_rd_enc.setObjectName("cabecera_sub")

        self.txt_rd_encabezado = QPlainTextEdit()
        self.txt_rd_encabezado.setReadOnly(True)
        self.txt_rd_encabezado.setFrameStyle(0)
        self.txt_rd_encabezado.setLineWrapMode(QPlainTextEdit.NoWrap)
        self.txt_rd_encabezado.setStyleSheet(
            "background:transparent; color:#8fe9ff; border:none; padding:0px;"
        )
        fuente_enc = QFont("Consolas", 8)
        fuente_enc.setStyleHint(QFont.Monospace)
        self.txt_rd_encabezado.setFont(fuente_enc)
        self.txt_rd_encabezado.setPlainText("Seleccione una tarjeta para ver su encabezado.")

        rd.addWidget(self.lbl_rd_titulo)
        rd.addWidget(self.lbl_rd_nombre)
        rd.addWidget(self.lbl_rd_desc)
        rd.addWidget(self.lbl_rd_meta)
        rd.addWidget(self.lbl_rd_enc)
        rd.addWidget(self.txt_rd_encabezado, 1)

        cuerpo.addWidget(self.right_panel)

        raiz.addLayout(cuerpo, 1)

        pie = QHBoxLayout()
        self.lbl_estado = QLabel("")
        self.lbl_estado.setObjectName("pie")
        pie.addWidget(self.lbl_estado)
        pie.addStretch()
        b_acerca = QPushButton("Acerca de")
        b_acerca.clicked.connect(self._acerca)
        pie.addWidget(b_acerca)

        b_val = QPushButton("Recargar y validar")
        b_val.clicked.connect(self._validar)
        pie.addWidget(b_val)

        ##QShortcut(QKeySequence("F1"), self).activated.connect(self._acerca)
        ##raiz.addLayout(pie)
        ##self._cargar_categorias()

        ## ➜ • Mostrar la Información Sobre el Desarrollador
        QShortcut(QKeySequence("F1"), self).activated.connect(self._acerca)

        ## ➜ • Mostrar / Ocultar Panel Izquierdo (Categorías)
        self.shortcut_left = QShortcut(QKeySequence("Ctrl+P"), self)
        self.shortcut_left.activated.connect(self.toggle_left_panel)

        ## ➜ • Mostrar / Ocultar Panel Derecho (Inspector)
        self.shortcut_right = QShortcut(QKeySequence("Ctrl+O"), self)
        self.shortcut_right.activated.connect(self.toggle_right_panel)

        raiz.addLayout(pie)

        self.right_panel.hide()

        self._cargar_categorias()

    # ======================================================
    # ENCABEZADOS DESCRIPTIVOS
    # ======================================================
    def _rutas_base(self):
        """Carpetas donde puede vivir encabezados.json / encabezados/"""
        return [
            Path_Assets.resource_path("."),
            os.path.dirname(os.path.abspath(__file__)),
            os.path.abspath("."),
        ]

    def _cargar_encabezados(self):
        """Lee encabezados.json y luego la carpeta encabezados/ (los .txt mandan)."""
        datos = {}

        # 1) Archivo JSON (base)
        for base in self._rutas_base():
            ruta = os.path.join(base, ARCHIVO_ENCABEZADOS)
            if os.path.exists(ruta):
                try:
                    with open(ruta, "r", encoding="utf-8") as f:
                        extra = json.load(f)
                    for k, v in extra.items():
                        datos[k] = v
                except (OSError, ValueError):
                    pass
                break

        # 2) Carpeta de .txt (sobrescribe lo anterior)
        for base in self._rutas_base():
            carpeta = os.path.join(base, CARPETA_ENCABEZADOS)
            if os.path.isdir(carpeta):
                for nombre in os.listdir(carpeta):
                    if nombre.lower().endswith(".txt"):
                        clave = os.path.splitext(nombre)[0]
                        try:
                            with open(os.path.join(carpeta, nombre), "r", encoding="utf-8") as f:
                                datos[clave] = f.read()
                        except OSError:
                            pass
                break

        return datos

    def _encabezado_de(self, herramienta):
        """Devuelve el encabezado del .json/.txt o uno generado de respaldo."""
        clave = getattr(herramienta, "id", "")
        if clave and self.encabezados.get(clave):
            return self.encabezados[clave]

        return (
            "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"              📦 {herramienta.nombre}\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "Desarrollado por: 👉 Cristian M. Veliz Cano\n"
            f"Versión: {herramienta.version}\n"
            f"Licencia: {getattr(herramienta, 'licencia', 'MIT')}\n"
            f"Repo: {herramienta.repo}\n\n"
            f"{herramienta.descripcion}\n"
        )

    # ======================================================
    # PANEL IZQUIERDO (Categorías) → Mostrar / Ocultar
    # ======================================================
    def toggle_left_panel(self):

        if self.panel_izq_visible:
            self.lista_cat.hide()
            self.panel_izq_visible = False
        else:
            self.lista_cat.setFixedWidth(ANCHO_PANEL_IZQ)
            self.lista_cat.show()
            self.panel_izq_visible = True

        self._repintar()

    # ======================================================
    # PANEL DERECHO (Inspector) → Mostrar / Ocultar
    # ======================================================
    def toggle_right_panel(self):

        if self.panel_der_visible:
            self.right_panel.hide()
            self.panel_der_visible = False
        else:
            self.right_panel.show()
            self.panel_der_visible = True

        self._repintar()

    def _mostrar_detalle_panel(self, herramienta):

        self.lbl_rd_nombre.setText(herramienta.nombre)
        self.lbl_rd_desc.setText(herramienta.descripcion)
        self.lbl_rd_meta.setText(
            f"Versión: {herramienta.version}\n"
            f"Categoría: {herramienta.categoria}\n"
            f"Repo: {herramienta.repo}"
        )
        self.txt_rd_encabezado.setPlainText(self._encabezado_de(herramienta))
        self.txt_rd_encabezado.verticalScrollBar().setValue(0)

    def keyPressEvent(self, event):

        if event.key() == Qt.Key_Escape:
            sys.exit()

        event.accept()

    def center_on_screen(self):
        screen = QApplication.primaryScreen().availableGeometry()
        w, h = 1080, 740
        x = (screen.width() - w) // 2
        y = (screen.height() - h) // 2+8
        self.setGeometry(x, y, w, h)

    def _cargar_categorias(self):
        self.lista_cat.addItem(QListWidgetItem(f"Todas ({len(self.herramientas)})"))
        for c in self.categorias:
            n = sum(1 for h in self.herramientas if h.categoria == c.id)
            self.lista_cat.addItem(QListWidgetItem(f"{c.nombre} ({n})"))
        self.lista_cat.setCurrentRow(0)

    # --------------------------------------------------------------- pintado
    def _cambio_categoria(self, fila):
        self.filtro_cat = None if fila <= 0 else self.categorias[fila - 1].id
        self._repintar()

    def _filtradas(self):
        texto = self.in_buscar.text().strip().lower()
        salida = []
        for h in self.herramientas:
            if self.filtro_cat and h.categoria != self.filtro_cat:
                continue
            if texto and texto not in (h.nombre + h.descripcion + h.repo).lower():
                continue
            salida.append(h)
        return salida

    def _limpiar_rejilla(self):
        while self.rejilla.count():
            item = self.rejilla.takeAt(0)
            w = item.widget()
            if w:
                w.setParent(None)   # lo saca YA del lienzo (mata el fantasma)
                w.deleteLater()

    # ----------------------------------------------------------- reflujo
    def _ancho_util(self):
        ancho = self.width()
        if self.panel_izq_visible:
            ancho -= ANCHO_PANEL_IZQ + self.rejilla.spacing()
        if self.panel_der_visible:
            ancho -= ANCHO_PANEL_DER + self.rejilla.spacing()
        ancho -= 45          # márgenes del layout + barra de scroll
        return ancho

    def _columnas(self):
        ancho = self._ancho_util()
        if ancho < 200:
            return COLS
        return max(1, ancho // (ANCHO_TARJETA + self.rejilla.spacing()))

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if hasattr(self, "rejilla"):
            self._repintar()

    def showEvent(self, event):
        super().showEvent(event)
        if hasattr(self, "rejilla"):
            self._repintar()

    def _repintar(self):
        self._limpiar_rejilla()
        visibles = self._filtradas()

        cols = self._columnas()

        # Se resetea SIEMPRE sobre un rango fijo: columnCount() miente tras vaciar
        for c in range(MAX_COLS_REJILLA):
            self.rejilla.setColumnStretch(c, 0)
        for c in range(cols):
            self.rejilla.setColumnStretch(c, 1)

        for i, h in enumerate(visibles):
            tarjeta = TarjetaHerramienta(h)
            tarjeta.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
            tarjeta.setMinimumWidth(170)
            tarjeta.clic.connect(self._mostrar_detalle_panel)
            tarjeta.clic.connect(self._abrir_detalle)
            self.rejilla.addWidget(tarjeta, i // cols, i % cols)

        self.lbl_estado.setText(
            f"Mostrando {len(visibles)} de {len(self.herramientas)} herramientas"
        )

    def _abrir_detalle(self, herramienta):
        print(self.image_paths)

        Path_Assets.resource_path("")
        DialogoDetalle(herramienta, self.image_paths, self).exec_()

    def _validar(self):
        from .catalogo import cargar, CatalogoError, resumen_validacion

        ok, texto = resumen_validacion()
        if not ok:
            QMessageBox.critical(self, "Manifiesto inválido", texto)
            return

        try:
            self.categorias, self.herramientas = cargar()
        except CatalogoError as e:
            QMessageBox.critical(self, "Error al recargar", str(e))
            return

        self.encabezados = self._cargar_encabezados()

        self.filtro_cat = None
        self.in_buscar.clear()
        self.lista_cat.blockSignals(True)
        self.lista_cat.clear()
        self.lista_cat.addItem(QListWidgetItem(f"Todas ({len(self.herramientas)})"))
        for c in self.categorias:
            n = sum(1 for h in self.herramientas if h.categoria == c.id)
            self.lista_cat.addItem(QListWidgetItem(f"{c.nombre} ({n})"))
        self.lista_cat.setCurrentRow(0)
        self.lista_cat.blockSignals(False)
        self._repintar()

        QMessageBox.information(self, "Manifiesto", texto)

    def _acerca(self):
        DialogoAcerca(self).exec_()

    def _ruta_im_soft(self) -> str:
        if hasattr(sys, "_MEIPASS"):
            return os.path.join(sys._MEIPASS, "Im_Soft", "")

        raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        path_images = os.path.join(raiz, "Im_Soft", "")

        return path_images

    def cargar_imagenes(self):
        ruta_im = self._ruta_im_soft()

        raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        path = os.path.join(raiz, "Im_Soft", "")
        self.image_paths = path