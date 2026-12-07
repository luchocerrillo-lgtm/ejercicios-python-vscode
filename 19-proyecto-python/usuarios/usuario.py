
import datetime
import hashlib
import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]


class Usuario:
    def __init__(self, nombre, apellidos, email, password,
                 tipo_documento="", tipo_usuario="Aprendiz"):
        self.nombre = nombre
        self.apellidos = apellidos
        self.email = email
        self.password = password
        self.tipo_documento = tipo_documento
        self.tipo_usuario = tipo_usuario  # Aprendiz, Administrativo o Egresado

    def registrar(self):
        fecha = datetime.date.today()
        cifrado = hashlib.sha256()
        cifrado.update(self.password.encode('utf8'))

        # Se nombran las columnas para que no falle aunque la tabla tenga
        # columnas extra (telefono, programa_id, tipo_usuario...)
        sql = ("INSERT INTO usuarios (nombre, apellidos, email, password, fecha, tipo_usuario) "
               "VALUES (%s, %s, %s, %s, %s, %s)")
        usuario = (self.nombre, self.apellidos, self.email,
                   cifrado.hexdigest(), fecha, self.tipo_usuario)

        try:
            cursor.execute(sql, usuario)
            database.commit()
            result = [cursor.rowcount, self]
        except Exception as e:
            database.rollback()
            print(f"Error al registrar: {e}")
            result = [0, self]

        return result

    def identificar(self):
        # Orden fijo del resultado:
        # 0 id, 1 nombre, 2 apellidos, 3 email, 4 password, 5 fecha, 6 tipo_usuario
        sql = ("SELECT id, nombre, apellidos, email, password, fecha, tipo_usuario "
               "FROM usuarios WHERE email = %s AND password = %s")
        cifrado = hashlib.sha256()
        cifrado.update(self.password.encode('utf8'))

        usuario = (self.email, cifrado.hexdigest())
        database.commit()
        cursor.execute(sql, usuario)
        result = cursor.fetchone()
        return result

    @staticmethod
    def existe(email):
        database.commit()
        cursor.execute("SELECT id FROM usuarios WHERE email = %s", (email,))
        return cursor.fetchone() is not None

    @staticmethod
    def cambiar_password(email, nueva):
        cifrado = hashlib.sha256(nueva.encode('utf8')).hexdigest()
        cursor.execute("UPDATE usuarios SET password = %s WHERE email = %s",
                       (cifrado, email))
        database.commit()
        return cursor.rowcount
