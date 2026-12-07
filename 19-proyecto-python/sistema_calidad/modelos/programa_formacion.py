"""Programas de formación."""
from dataclasses import dataclass
from typing import Optional

from sistema_calidad.config import MODALIDADES


@dataclass
class ProgramaFormacion:
    codigo: str          # Código programa de formación
    nombre: str          # Nombre
    modalidad: str       # Presencial - Virtual - A Distancia
    id: Optional[int] = None

    MODALIDADES = MODALIDADES

    def __post_init__(self):
        if not self.codigo or not self.nombre:
            raise ValueError("El código y el nombre son obligatorios.")
        if self.modalidad not in self.MODALIDADES:
            raise ValueError(f"Modalidad inválida. Use: {self.MODALIDADES}")

    def __str__(self):
        return f"[{self.codigo}] {self.nombre} - {self.modalidad}"
