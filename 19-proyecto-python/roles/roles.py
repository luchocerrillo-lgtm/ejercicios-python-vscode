"""Roles del sistema de calidad. Un usuario puede tener varios roles y
entra al sistema por UNO de ellos (el que elija al iniciar)."""
from usuarios.conexion import conectar
from usuarios.sesion import pedir_login
from roles.config import ROLES_CALIDAD

database, cursor = conectar()


def roles_de_usuario(usuario_id):
    database.commit()
    cursor.execute("SELECT rol FROM usuario_rol_calidad WHERE usuario_id = %s ORDER BY rol",
                   (usuario_id,))
    return [fila[0] for fila in cursor.fetchall()]


def buscar_usuario(email):
    database.commit()
    cursor.execute("SELECT id, nombre, apellidos FROM usuarios WHERE email = %s", (email,))
    return cursor.fetchone()


def asignar_rol(usuario_id, rol):
    if rol not in ROLES_CALIDAD:
        raise ValueError(f"Rol inválido. Use: {ROLES_CALIDAD}")
    cursor.execute("INSERT IGNORE INTO usuario_rol_calidad (usuario_id, rol) VALUES (%s, %s)",
                   (usuario_id, rol))
    database.commit()
    return cursor.rowcount


def quitar_rol(usuario_id, rol):
    cursor.execute("DELETE FROM usuario_rol_calidad WHERE usuario_id = %s AND rol = %s",
                   (usuario_id, rol))
    database.commit()
    return cursor.rowcount


def elegir_rol(usuario):
    """Muestra los roles del usuario y devuelve el elegido (o None)."""
    roles = roles_de_usuario(usuario[0])
    if not roles:
        print("\n⚠️  No tienes ningún rol de calidad asignado. "
              "Pídele al Aseguramiento Nacional que te asigne uno.")
        return None
    if len(roles) == 1:
        print(f"\nEntrando con el rol: {roles[0]}")
        return roles[0]
    print("\n¿Con qué rol quieres entrar?")
    for i, rol in enumerate(roles, start=1):
        print(f"  {i}. {rol}")
    while True:
        op = input("Rol (Enter para cancelar): ").strip()
        if op == "":
            return None
        if op.isdigit() and 1 <= int(op) <= len(roles):
            return roles[int(op) - 1]
        print("❌ Opción no válida.")


def entrar_con_rol(rol_requerido=None):
    """Login + elección de rol. Devuelve (usuario, rol) o None.
    Si rol_requerido está definido, el usuario debe tenerlo."""
    usuario = pedir_login()
    if not usuario:
        return None
    if rol_requerido:
        if rol_requerido not in roles_de_usuario(usuario[0]):
            print(f"⚠️  Tu usuario no tiene el rol «{rol_requerido}».")
            return None
        return usuario, rol_requerido
    rol = elegir_rol(usuario)
    return (usuario, rol) if rol else None
