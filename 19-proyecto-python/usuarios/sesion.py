"""Inicio de sesión reutilizable por cualquier carpeta (para sus main.py)."""
import usuarios.usuario as modelo


def pedir_login(intentos=3):
    """Pide correo y contraseña. Devuelve la tupla del usuario o None.
    Tupla: 0 id, 1 nombre, 2 apellidos, 3 email, 4 password, 5 fecha, 6 tipo_usuario"""
    for _ in range(intentos):
        email = input("Correo: ").strip()
        password = input("Contraseña: ")
        login = modelo.Usuario("", "", email, password).identificar()
        if login:
            print(f"\nBienvenido {login[1]} {login[2]}")
            return login
        print("❌ El correo o la contraseña no coinciden.")
    return None
