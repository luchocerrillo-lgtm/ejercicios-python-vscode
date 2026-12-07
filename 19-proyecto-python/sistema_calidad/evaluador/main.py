"""Ejecutar solo esta carpeta:  python main.py  (desde evaluador/)"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from roles.roles import entrar_con_rol
from roles.config import ROL_EVALUADOR
from sistema_calidad.evaluador.evaluador import menu_evaluador


def main():
    acceso = entrar_con_rol(ROL_EVALUADOR)
    if acceso:
        menu_evaluador(acceso[0])


if __name__ == "__main__":
    main()
