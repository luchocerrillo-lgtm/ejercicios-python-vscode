"""Ejecutar solo esta carpeta:  python main.py  (desde roles/)"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from roles.roles import entrar_con_rol, roles_de_usuario


def main():
    print("=== ROLES DE CALIDAD ===")
    acceso = entrar_con_rol()
    if acceso:
        usuario, rol = acceso
        print(f"\n{usuario[1]} {usuario[2]} entró como: {rol}")
        print("Todos tus roles:", ", ".join(roles_de_usuario(usuario[0])))


if __name__ == "__main__":
    main()
