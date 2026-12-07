"""Ejecutar solo esta carpeta:  python main.py  (desde notas/)"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from usuarios.sesion import pedir_login
from notas.acciones import Acciones


def main():
    print("=== MIS NOTAS ===")
    usuario = pedir_login()
    if not usuario:
        return
    acc = Acciones()
    while True:
        print("\n1. Crear nota\n2. Mostrar notas\n3. Eliminar nota\n0. Salir")
        op = input("Opción: ").strip()
        if op == "1":
            acc.crear(usuario)
        elif op == "2":
            acc.mostrar(usuario)
        elif op == "3":
            acc.borrar(usuario)
        elif op == "0":
            break


if __name__ == "__main__":
    main()
