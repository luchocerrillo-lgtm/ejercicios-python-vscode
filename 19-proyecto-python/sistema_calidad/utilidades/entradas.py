"""Funciones para pedir datos por consola con validación."""
from datetime import date, datetime

from sistema_calidad.utilidades.config import FORMATO_FECHA


def pedir_fecha(mensaje="Fecha inicio (AAAA-MM-DD): ") -> date:
    while True:
        try:
            return datetime.strptime(input(mensaje).strip(), FORMATO_FECHA).date()
        except ValueError:
            print("❌ Fecha inválida. Use el formato AAAA-MM-DD.")


def pedir_id(mensaje, validos):
    """Pide un número que esté en 'validos'. Enter vacío = cancelar (None)."""
    validos = set(validos)
    while True:
        valor = input(mensaje).strip()
        if valor == "":
            return None
        if valor.isdigit() and int(valor) in validos:
            return int(valor)
        print("❌ Opción no válida.")


def pedir_entero(mensaje, minimo, maximo):
    """Número entero entre minimo y maximo. Enter vacío = omitir (None)."""
    while True:
        valor = input(mensaje).strip()
        if valor == "":
            return None
        if valor.isdigit() and minimo <= int(valor) <= maximo:
            return int(valor)
        print(f"❌ Escribe un número entre {minimo} y {maximo}.")
