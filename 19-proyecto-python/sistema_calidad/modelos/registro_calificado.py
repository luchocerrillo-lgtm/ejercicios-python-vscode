"""Registro calificado y sus fechas calculadas."""
from dataclasses import dataclass, field
from datetime import date
from typing import Optional

from sistema_calidad.config import (
    ANIOS_SEGUNDA_AUTOEVALUACION, ANIOS_TERCERA_AUTOEVALUACION,
    DIAS_PRIMERA_AUTOEVALUACION, DURACION_REGISTRO_ANIOS)
from sistema_calidad.modelos.programa_formacion import ProgramaFormacion
from sistema_calidad.utilidades.fechas import sumar_anios, sumar_dias


@dataclass
class RegistroCalificado:
    programa: ProgramaFormacion
    fecha_inicio: date
    centro: str = ""
    centro_id: Optional[int] = None
    id: Optional[int] = None
    estado: str = "Vigente"
    fecha_final: date = field(init=False)
    fecha_renovacion: date = field(init=False)
    fecha_autoevaluacion_1: date = field(init=False)
    fecha_autoevaluacion_2: date = field(init=False)
    fecha_autoevaluacion_3: date = field(init=False)

    def __post_init__(self):
        self.calcular_fechas()

    def calcular_fechas(self):
        """Todas las fechas se calculan a partir de la fecha de inicio."""
        self.fecha_final = sumar_anios(self.fecha_inicio, DURACION_REGISTRO_ANIOS)
        self.fecha_renovacion = self.fecha_final
        self.fecha_autoevaluacion_1 = sumar_dias(self.fecha_inicio, DIAS_PRIMERA_AUTOEVALUACION)
        self.fecha_autoevaluacion_2 = sumar_anios(self.fecha_inicio, ANIOS_SEGUNDA_AUTOEVALUACION)
        self.fecha_autoevaluacion_3 = sumar_anios(self.fecha_inicio, ANIOS_TERCERA_AUTOEVALUACION)

    def resumen(self) -> str:
        dias2 = (self.fecha_autoevaluacion_2 - self.fecha_inicio).days
        dias3 = (self.fecha_autoevaluacion_3 - self.fecha_inicio).days
        n = f"N° {self.id} · " if self.id else ""
        return (
            f"{n}Programa: {self.programa}   Centro: {self.centro or '-'}   Estado: {self.estado}\n"
            f"  Fecha inicio:            {self.fecha_inicio}\n"
            f"  Fecha final ({DURACION_REGISTRO_ANIOS} años):    {self.fecha_final}\n"
            f"  Fecha de renovación:     {self.fecha_renovacion}\n"
            f"  1ª Autoevaluación:       {self.fecha_autoevaluacion_1} ({DIAS_PRIMERA_AUTOEVALUACION} días)\n"
            f"  2ª Autoevaluación:       {self.fecha_autoevaluacion_2} ({dias2} días)\n"
            f"  3ª Autoevaluación:       {self.fecha_autoevaluacion_3} ({dias3} días)"
        )
