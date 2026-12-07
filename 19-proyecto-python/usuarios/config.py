"""Configuración de la carpeta usuarios (también guarda la conexión a la BD
que usan todas las demás carpetas).  Se puede cambiar con variables de entorno."""
import os

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),   # en XAMPP suele estar vacía
    "database": os.getenv("DB_NAME", "master_python"),
}

DOMINIOS_VALIDOS = (
    "@soy.sena.edu.co", "@sena.edu.co", "@sena.edu.com",
    "@hotmail.com", "@yahoo.com", "@gmail.com",
)
TIPOS_USUARIO = {"1": "Aprendiz", "2": "Administrativo", "3": "Egresado"}
