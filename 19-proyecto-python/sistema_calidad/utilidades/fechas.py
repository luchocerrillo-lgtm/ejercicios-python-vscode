"""Utilidades para el cálculo de fechas (se calculan, no se digitan)."""
from datetime import date, timedelta


def sumar_anios(fecha: date, anios: float) -> date:
    """Suma años (admite decimales, ej. 2.5) a una fecha."""
    meses = round(anios * 12)
    año = fecha.year + (fecha.month - 1 + meses) // 12
    mes = (fecha.month - 1 + meses) % 12 + 1
    dia = fecha.day
    while True:
        try:
            return date(año, mes, dia)
        except ValueError:  # ej. 29 feb / 31 de mes corto
            dia -= 1


def sumar_dias(fecha: date, dias: int) -> date:
    return fecha + timedelta(days=dias)
