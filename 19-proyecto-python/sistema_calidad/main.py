"""Sistema de información - Aseguramiento de la calidad (SENA).
Se entra por UNO de los roles del usuario:  python main.py  (desde sistema_calidad/)"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from roles.roles import elegir_rol, roles_de_usuario
from roles.config import ROL_EVALUADOR, ROL_NACIONAL, ROL_REGIONAL
from usuarios.sesion import pedir_login
from sistema_calidad.nacional.aseguramiento_nacional import menu_nacional
from sistema_calidad.regional.aseguramiento_regional import menu_regional
from sistema_calidad.evaluador.evaluador import menu_evaluador


def iniciar(usuario):
    """Con el usuario ya identificado: elige el rol y abre su menú."""
    while True:
        rol = elegir_rol(usuario)
        if rol == ROL_NACIONAL:
            menu_nacional(usuario)
        elif rol == ROL_REGIONAL:
            menu_regional(usuario)
        elif rol == ROL_EVALUADOR:
            menu_evaluador(usuario)
        else:
            return
        if len(roles_de_usuario(usuario[0])) < 2:
            return
        if input("\n¿Entrar con otro rol? (s/n): ").strip().lower() != "s":
            return


def main():
    print("\n===== SISTEMAS DE INFORMACIÓN · ASEGURAMIENTO DE LA CALIDAD =====")
    usuario = pedir_login()
    if usuario:
        iniciar(usuario)
    print("Hasta luego.")


if __name__ == "__main__":
    main()
