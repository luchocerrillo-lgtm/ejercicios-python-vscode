"""Ejecutar solo esta carpeta:  python main.py  (desde nacional/)"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from roles.roles import entrar_con_rol
from roles.config import ROL_NACIONAL
from sistema_calidad.nacional.aseguramiento_nacional import menu_nacional


def main():
    acceso = entrar_con_rol(ROL_NACIONAL)
    if acceso:
        menu_nacional(acceso[0])


if __name__ == "__main__":
    main()
