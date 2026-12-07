"""Ejecutar solo esta carpeta:  python main.py  (desde autoevaluacion/)"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from usuarios.sesion import pedir_login
from autoevaluacion.evaluar import Autoevaluacion
from autoevaluacion.config import TIPOS


def main():
    print("=== AUTOEVALUACIÓN ===")
    usuario = pedir_login()
    if not usuario:
        return
    ev = Autoevaluacion()
    while True:
        print("\n1. Hacer mi autoevaluación\n2. Ver resultados\n0. Salir")
        op = input("Opción: ").strip()
        if op == "1":
            ev.autoevaluar(usuario, usuario[6])
        elif op == "2":
            ev.ver_resultados(usuario)
        elif op == "0":
            break


if __name__ == "__main__":
    main()
