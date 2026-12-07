"""Ejecutar solo esta carpeta:  python main.py  (desde usuarios/)"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from usuarios.acciones import Acciones


def main():
    print("\nAcciones disponibles:\n    - registro\n    - login\n    - recuperar\n")
    acc = Acciones()
    accion = input("¿Qué quieres hacer?: ").strip().lower()
    if accion == "registro":
        acc.registro()
    elif accion == "login":
        acc.login()
    elif accion == "recuperar":
        acc.recuperar_password()


if __name__ == "__main__":
    main()
