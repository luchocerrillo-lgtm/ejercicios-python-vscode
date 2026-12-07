"""Ejecutar solo esta carpeta:  python main.py  (desde regional/)"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from roles.roles import entrar_con_rol
from roles.config import ROL_REGIONAL
from sistema_calidad.regional.aseguramiento_regional import menu_regional


def main():
    acceso = entrar_con_rol(ROL_REGIONAL)
    if acceso:
        menu_regional(acceso[0])


if __name__ == "__main__":
    main()
