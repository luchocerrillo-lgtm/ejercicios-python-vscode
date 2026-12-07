"""Programa principal: registro, login, recuperar contraseña y, tras el login,
menú con notas, autoevaluaciones y el sistema de calidad por roles."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from usuarios import acciones


def main():
    print("""
Acciones disponibles:
    - registro
    - login
    - recuperar
""")
    hazEl = acciones.Acciones()
    accion = input("¿Qué quieres hacer?: ").strip().lower()

    if accion == "registro":
        hazEl.registro()
    elif accion == "login":
        hazEl.login()
    elif accion == "recuperar":
        hazEl.recuperar_password()


if __name__ == "__main__":
    main()
