
import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

def nivel(promedio):
    if promedio >= 5:
        return "Plenamente"
    elif promedio >= 4.49:
        return "Alto grado"
    elif promedio >= 3.99:
        return "Aceptablemente"
    elif promedio >= 3.49:
        return "Insatisfactoriamente"
    elif promedio >= 2.99:
        return "No se cumple"
    else:
        return "Requiere mejoras"
              
class Autoevaluacion:
    # usuario = tupla que devuelve el login:
    # 0 id, 1 nombre, 2 apellidos, 3 email, 4 password, 5 fecha, 6 tipo_usuario

    def autoevaluar(self, usuario, tipo):
        if usuario[6] != tipo:
            print(f"\n⚠️  Esta autoevaluación es para el perfil {tipo}. "
                  f"Tu perfil es {usuario[6]}.")
            return

        database.commit()  # refresca los datos de la conexión
        cursor.execute(
            "SELECT id, pregunta FROM preguntas_autoevaluacion WHERE tipo = %s ORDER BY id",
            (tipo,))
        preguntas = cursor.fetchall()

        if not preguntas:
            print("\n⚠️  No hay preguntas cargadas. Ejecuta autoevaluacion.sql primero.")
            return

        print(f"\n--- AUTOEVALUACIÓN: {tipo.upper()} ---")
        print("Califica de 1 a 5 (1 = no se cumple, 5 = plenamente)\n")

        respuestas = []
        for numero, (id_pregunta, texto) in enumerate(preguntas, start=1):
            while True:
                valor = input(f"{numero}. {texto}: ").strip()
                if valor in ("1", "2", "3", "4", "5"):
                    break
                print("❌ Escribe un número entero del 1 al 5.")
            respuestas.append((id_pregunta, int(valor)))

        comentario = input("\nComentario adicional (Enter para omitir): ").strip() or None
        promedio = round(sum(v for _, v in respuestas) / len(respuestas), 2)

        try:
            cursor.execute(
                "INSERT INTO autoevaluaciones (usuario_id, tipo, promedio, comentario) "
                "VALUES (%s, %s, %s, %s)",
                (usuario[0], tipo, promedio, comentario))
            id_autoevaluacion = cursor.lastrowid
            cursor.executemany(
                "INSERT INTO autoevaluacion_respuestas (autoevaluacion_id, pregunta_id, puntaje) "
                "VALUES (%s, %s, %s)",
                [(id_autoevaluacion, p, v) for p, v in respuestas])
            database.commit()
        except Exception as e:
            database.rollback()
            print(f"\n❌ No se pudo guardar la autoevaluación: {e}")
            return

        print(f"\n✅ Autoevaluación guardada. Promedio: {promedio:.2f} ({nivel(promedio)})")

    def ver_resultados(self, usuario):
        database.commit()  # para ver también los datos más recientes
        cursor.execute(
            "SELECT id, tipo, fecha, promedio FROM autoevaluaciones "
            "WHERE usuario_id = %s ORDER BY fecha DESC, id DESC", (usuario[0],))
        filas = cursor.fetchall()

        print("\n--- TUS RESULTADOS ---")
        if not filas:
            print("Aún no has realizado ninguna autoevaluación.")
        else:
            print(f"{'N°':<5}{'Perfil':<16}{'Fecha':<18}{'Promedio':<10}Nivel")
            for id_eval, tipo, fecha, promedio in filas:
                promedio = float(promedio)
                print(f"{id_eval:<5}{tipo:<16}{fecha.strftime('%Y-%m-%d %H:%M'):<18}"
                      f"{promedio:<10.2f}{nivel(promedio)}")

            detalle = input("\nEscribe el N° para ver el detalle (Enter para volver): ").strip()
            if detalle.isdigit():
                self.detalle(usuario, int(detalle))

        if usuario[6] == "Administrativo":
            self.resumen_general()

    def detalle(self, usuario, id_autoevaluacion):
        cursor.execute(
            "SELECT p.pregunta, r.puntaje "
            "FROM autoevaluacion_respuestas r "
            "INNER JOIN autoevaluaciones a ON a.id = r.autoevaluacion_id "
            "INNER JOIN preguntas_autoevaluacion p ON p.id = r.pregunta_id "
            "WHERE r.autoevaluacion_id = %s AND a.usuario_id = %s ORDER BY p.id",
            (id_autoevaluacion, usuario[0]))
        filas = cursor.fetchall()

        if not filas:
            print("⚠️  No encontré esa autoevaluación entre las tuyas.")
            return

        print(f"\n--- DETALLE DE LA AUTOEVALUACIÓN N° {id_autoevaluacion} ---")
        for pregunta, puntaje in filas:
            print(f"  {puntaje}/5  {pregunta}")

        cursor.execute("SELECT comentario FROM autoevaluaciones WHERE id = %s",
                       (id_autoevaluacion,))
        comentario = cursor.fetchone()[0]
        if comentario:
            print(f"\n  Comentario: {comentario}")

    def resumen_general(self):
        cursor.execute(
            "SELECT tipo, COUNT(*), ROUND(AVG(promedio), 2) FROM autoevaluaciones "
            "GROUP BY tipo ORDER BY tipo")
        filas = cursor.fetchall()

        print("\n--- RESUMEN GENERAL (solo administrativos) ---")
        if not filas:
            print("Todavía no hay autoevaluaciones registradas.")
            return
        print(f"{'Perfil':<16}{'Cantidad':<10}{'Promedio':<10}Nivel")
        for tipo, cantidad, promedio in filas:
            promedio = float(promedio)
            print(f"{tipo:<16}{cantidad:<10}{promedio:<10.2f}{nivel(promedio)}")
