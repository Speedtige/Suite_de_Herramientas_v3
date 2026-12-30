
# -*- coding: utf-8 -*-
"""Tarjeta reutilizable del catálogo. Se hace clic y emite la herramienta."""
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import QFrame, QVBoxLayout, QLabel


class TarjetaHerramienta(QFrame):
    clic = pyqtSignal(object)

    def __init__(self, herramienta, parent=None):
        super().__init__(parent)
        self.herramienta = herramienta
        self.setObjectName("tarjeta")
        self.setFixedSize(250, 120)
        self.setCursor(Qt.PointingHandCursor)
        self.setToolTip(herramienta.descripcion)

        lay = QVBoxLayout(self)
        lay.setContentsMargins(12, 10, 12, 10)
        lay.setSpacing(4)

        from PyQt5.QtGui import QFontMetrics
        titulo = QLabel()
        titulo.setObjectName("tarjeta_titulo")
        fm = QFontMetrics(titulo.font())
        titulo.setText(fm.elidedText(herramienta.nombre, Qt.ElideRight, 222))
        titulo.setToolTip(herramienta.nombre)
        lay.addWidget(titulo)

        desc = QLabel(herramienta.descripcion or "(sin descripción)")
        desc.setObjectName("tarjeta_desc")
        desc.setWordWrap(True)
        lay.addWidget(desc, 1)

        etiqueta = herramienta.categoria
        if herramienta.estado != "activo":
            etiqueta += f"  ·  {herramienta.estado}"
        pie = QLabel(f"{'v' + herramienta.version if herramienta.version else '—'}"
                     f"  ·  {etiqueta}")
        
        pie.setObjectName("tarjeta_pie")
        lay.addWidget(pie)

    def mousePressEvent(self, evento):
        if evento.button() == Qt.LeftButton:
            self.clic.emit(self.herramienta)
        super().mousePressEvent(evento)