
import usuarios.usuario as modelo
import notas.acciones
import autoevaluacion.evaluar as evaluar
from usuarios.config import DOMINIOS_VALIDOS, TIPOS_USUARIO


class Acciones:
    def __init__(self):
        self.dominios_validos = DOMINIOS_VALIDOS

    def validar_correo(self, email):
        return email.lower().endswith(self.dominios_validos)

    def elegir_tipo(self):
        print("""
        ¿Cuál es tu perfil?
        1. Aprendiz
        2. Administrativo
        3. Egresado
        """)
        tipos = TIPOS_USUARIO
        while True:
            opcion = input("Elige 1, 2 o 3: ").strip()
            if opcion in tipos:
                return tipos[opcion]
            print("❌ Opción no válida.")

    def registro(self):
        print("\nOk!! Vamos a registrarte en el sistema...")
        nombre = input("¿Cuál es tu nombre?: ")
        apellidos = input("¿Cuáles son tus apellidos?: ")
        tipo_usuario = self.elegir_tipo()

        while True:
            email = input("Introduce tu email institucional SENA (o personal si eres egresado): ").strip()
            if self.validar_correo(email):
                break
            else:
                print("❌ Correo no válido. Debe terminar en @soy.sena.edu.co, @sena.edu.co, @sena.edu.com, @gmail.com, @hotmail.com o @yahoo.com.")

        password = input("Introduce tu contraseña: ")

        usuario = modelo.Usuario(nombre, apellidos, email, password,
                                 tipo_usuario=tipo_usuario)
        registro = usuario.registrar()

        if registro[0] >= 1:
            print(f"\nPerfecto {registro[1].nombre}, te has registrado como {tipo_usuario} con el email {registro[1].email}")
        else:
            print("\nNo te has registrado correctamente!!")

    def recuperar_password(self):
        print("\n--- APARTADO DE RECUPERACIÓN DE CONTRASEÑA ---")
        email = input("Introduce tu correo registrado: ").strip()

        if not self.validar_correo(email):
            print("❌ El formato o dominio del correo no es válido.")
            return

        if not modelo.Usuario.existe(email):
            print("⚠️ No encontramos ningún usuario registrado con ese correo.")
            return

        nueva = input("Introduce tu nueva contraseña: ")
        confirmar = input("Confirma tu nueva contraseña: ")
        if not nueva or nueva != confirmar:
            print("❌ Las contraseñas no coinciden. Intenta nuevamente.")
            return
        modelo.Usuario.cambiar_password(email, nueva)
        print("✅ ¡Tu contraseña ha sido actualizada correctamente!")

    def login(self):
        print("\nVale!! Identifícate en el sistema...")
        email = input("Introduce tu email: ").strip()
        password = input("Introduce tu contraseña: ")

        try:
            usuario = modelo.Usuario('', '', email, password)
            login = usuario.identificar()
        except Exception as e:
            print(f"\nNo se pudo consultar la base de datos: {e}")
            return

        if login:
            print(f"\nBienvenido {login[1]}, te has registrado en el sistema el {login[5]}")
            self.menu_principal(login)
        else:
            print("\nLogin incorrecto!! El email o la contraseña no coinciden")

    def menu_principal(self, usuario):
        # usuario = tupla del login: 0 id, 1 nombre, 2 apellidos, 3 email,
        # 4 password, 5 fecha, 6 tipo_usuario
        evaluador = evaluar.Autoevaluacion()

        while True:
            print(f"""
        ===== MENÚ PRINCIPAL ({usuario[6]}) =====
        1. Autoevaluación para aprendices
        2. Autoevaluación para administrativos
        3. Autoevaluación para egresados
        4. Ver resultados de la autoevaluación
        5. Mis notas
        6. Sistema de aseguramiento de la calidad (por roles)
        7. Salir
        """)
            opcion = input("Elige una opción (1-7): ").strip()

            if opcion == "1":
                evaluador.autoevaluar(usuario, "Aprendiz")
            elif opcion == "2":
                evaluador.autoevaluar(usuario, "Administrativo")
            elif opcion == "3":
                evaluador.autoevaluar(usuario, "Egresado")
            elif opcion == "4":
                evaluador.ver_resultados(usuario)
            elif opcion == "5":
                self.proximasAcciones(usuario)
            elif opcion == "6":
                from sistema_calidad.main import iniciar
                iniciar(usuario)
            elif opcion == "7":
                print(f"Ok {usuario[1]}, hasta pronto!!")
                exit()
            else:
                print("❌ Opción no válida. Elige un número del 1 al 7.")

    def proximasAcciones(self, usuario):
        print("""
        Acciones disponibles:
        - Crear nota (crear)
        - Mostrar tus notas (mostrar)
        - Eliminar nota (eliminar)
        - Volver al menú principal (volver)
        - Salir (salir)
        """)

        accion = input("¿Qué quieres hacer?: ").strip().lower()
        hazEl = notas.acciones.Acciones()

        if accion == "crear":
            hazEl.crear(usuario)
            self.proximasAcciones(usuario)
        elif accion == "mostrar":
            hazEl.mostrar(usuario)
            self.proximasAcciones(usuario)
        elif accion == "eliminar":
            hazEl.borrar(usuario)
            self.proximasAcciones(usuario)
        elif accion == "volver":
            return
        elif accion == "salir":
            print(f"Ok {usuario[1]}, hasta pronto!!")
            exit()
        else:
            print("❌ Acción no válida.")
            self.proximasAcciones(usuario)

