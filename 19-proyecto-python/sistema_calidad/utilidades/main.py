"""Prueba del cálculo de fechas:  python main.py  (desde utilidades/)"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from sistema_calidad.utilidades.entradas import pedir_fecha
from sistema_calidad.utilidades.fechas import sumar_anios, sumar_dias
from sistema_calidad import config


def main():
    inicio = pedir_fecha("Fecha de inicio del registro (AAAA-MM-DD): ")
    print(f"Fecha final ({config.DURACION_REGISTRO_ANIOS} años): {sumar_anios(inicio, config.DURACION_REGISTRO_ANIOS)}")
    print(f"1ª autoevaluación ({config.DIAS_PRIMERA_AUTOEVALUACION} días): {sumar_dias(inicio, config.DIAS_PRIMERA_AUTOEVALUACION)}")
    print(f"2ª autoevaluación ({config.ANIOS_SEGUNDA_AUTOEVALUACION} años): {sumar_anios(inicio, config.ANIOS_SEGUNDA_AUTOEVALUACION)}")
    print(f"3ª autoevaluación ({config.ANIOS_TERCERA_AUTOEVALUACION} años): {sumar_anios(inicio, config.ANIOS_TERCERA_AUTOEVALUACION)}")


if __name__ == "__main__":
    main()
