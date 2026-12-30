
# -*- coding: utf-8 -*-
"""Modelos de datos. Sin Qt: puro y testeable."""
from dataclasses import dataclass, field
from typing import List, Tuple


@dataclass
class Categoria:
    id: str
    nombre: str
    descripcion: str = ""
    sobre: str = ""


@dataclass
class Herramienta:
    id: str
    nombre: str
    categoria: str
    descripcion: str = ""
    repo: str = ""
    version: str = ""
    licencia: str = "MIT"
    icono: str = ""
    exe_candidatos: List[str] = field(default_factory=list)
    fuente_candidatos: List[str] = field(default_factory=list)
    requisitos: List[str] = field(default_factory=list)
    atajos: List[Tuple[str, str]] = field(default_factory=list)
    sobre: str = ""
    estado: str = "activo"
    descarga_exe: str = ""
    rama: str = "main"

    @property
    def url(self) -> str:
        return f"https://github.com/{self.repo}" if self.repo else ""

    @property
    def nombre_completo(self) -> str:
        return f"{self.nombre} v{self.version}" if self.version else self.nombre

    @classmethod
    def desde_dict(cls, d: dict) -> "Herramienta":
        d = dict(d)
        d["atajos"] = [tuple(x) for x in d.get("atajos", [])]
        validos = set(cls.__dataclass_fields__.keys())
        return cls(**{k: v for k, v in d.items() if k in validos})