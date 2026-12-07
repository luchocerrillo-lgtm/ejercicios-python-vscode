"""Conexión única a MySQL/MariaDB compartida por todas las carpetas."""
import mysql.connector
from usuarios.config import DB_CONFIG

_conexion = None


def conectar():
    """Devuelve [conexion, cursor]. Reutiliza la misma conexión."""
    global _conexion
    try:
        if _conexion is None or not _conexion.is_connected():
            _conexion = mysql.connector.connect(**DB_CONFIG)
        else:
            _conexion.ping(reconnect=True)
    except mysql.connector.Error as e:
        print(f"\n❌ No se pudo conectar a la base de datos: {e}")
        print("   Revisa que XAMPP/MySQL esté encendido y que hayas ejecutado basedatos.sql")
        raise SystemExit(1)
    return [_conexion, _conexion.cursor(buffered=True)]
