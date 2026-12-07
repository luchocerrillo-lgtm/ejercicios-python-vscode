"""Prueba de los modelos (sin base de datos):  python main.py  (desde modelos/)"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from sistema_calidad.modelos.programa_formacion import ProgramaFormacion
from sistema_calidad.modelos.registro_calificado import RegistroCalificado
from sistema_calidad.utilidades.entradas import pedir_fecha


def main():
    codigo = input("Código programa: ").strip()
    nombre = input("Nombre: ").strip()
    print("Modalidad: " + ", ".join(ProgramaFormacion.MODALIDADES))
    modalidad = input("Modalidad: ").strip().title()
    try:
        programa = ProgramaFormacion(codigo, nombre, modalidad)
    except ValueError as e:
        print("Error:", e)
        return
    print("\n" + RegistroCalificado(programa, pedir_fecha()).resumen())


if __name__ == "__main__":
    main()
