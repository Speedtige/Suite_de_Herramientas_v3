
# -*- coding: utf-8 -*-
"""QSS común de la suite. Cyberpunk, legible, sobrio."""

ESTILO_PRO = """
QWidget { background-color:#0b0e14; color:#d7e3ea;
          font-family:'Segoe UI',Arial,sans-serif; font-size:13px; }
QLabel { color:#cfd8e3; }
QLabel#cabecera_titulo { color:#00f0ff; font-size:22px; font-weight:bold; letter-spacing:4px; }
QLabel#cabecera_sub { color:#6f8093; font-size:11px; }
QLabel#pie { color:#4d5a68; font-size:10px; }

QLineEdit { background:#141923; border:1px solid #2a3646; border-radius:4px;
            padding:7px; color:#fff; selection-background-color:#ff0055; }
QLineEdit:focus { border:1px solid #00f0ff; }

QPushButton { background:#141923; border:1px solid #2a3646; border-radius:4px;
              color:#cfe9ff; padding:7px 14px; }
QPushButton:hover { border-color:#00f0ff; color:#00f0ff; }
QPushButton:pressed { background:#0f1620; }

QPushButton#btn_principal { background:#ff0055; border:1px solid #ff0055;
    color:#fff; font-weight:bold; padding:9px 18px; }
QPushButton#btn_principal:hover { background:#fff; color:#ff0055; }

QListWidget { background:#0d131c; border:1px solid #1d2939; border-radius:4px; padding:4px; }
QListWidget::item { padding:7px 9px; border-radius:3px; color:#cfe9ff; }
QListWidget::item:selected { background:#ff0055; color:#fff; }
QListWidget::item:hover { background:#141923; }

QFrame#tarjeta { background:#101722; border:1px solid #1d2939;
                 border-left:3px solid #2a3646; border-radius:5px; }
QFrame#tarjeta:hover { border:1px solid #00f0ff; border-left:3px solid #00f0ff;
                       background:#141d29; }
QLabel#tarjeta_titulo { color:#00f0ff; font-weight:bold; font-size:13px; }
QLabel#tarjeta_desc { color:#7f8fa0; font-size:11px; }
QLabel#tarjeta_pie { color:#5a6a7a; font-size:10px; }

QScrollArea { border:none; }
QScrollBar:vertical { background:#0b0e14; width:10px; }
QScrollBar::handle:vertical { background:#22303f; border-radius:5px; min-height:26px; }
QScrollBar::handle:vertical:hover { background:#00f0ff; }
QScrollBar::add-line, QScrollBar::sub-line { height:0; }

QTextEdit#ficha, QTextBrowser#ficha { background:#05070a; border:1px solid #22303f;
                  border-radius:4px; color:#cfe9ff; font-size:12px; }
QToolTip { background:#101722; color:#cfe9ff; border:1px solid #00f0ff; }
"""