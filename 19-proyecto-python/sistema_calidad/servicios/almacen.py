"""Almacenamiento en la base de datos (master_python): programas, registros
calificados, condiciones, autoevaluaciones, evaluadores y evidencias."""
from usuarios.conexion import conectar
from sistema_calidad.modelos.programa_formacion import ProgramaFormacion
from sistema_calidad.modelos.registro_calificado import RegistroCalificado
from sistema_calidad.servicios.config import ESTADO_EN_PROCESO, ESTADO_FINALIZADA
from sistema_calidad.config import CALIFICACION_MIN, CALIFICACION_MAX

db, cur = conectar()


def _leer(sql, params=()):
    db.commit()                      # refresca los datos de la conexión
    cur.execute(sql, params)
    return cur.fetchall()


def _ejecutar(sql, params=()):
    try:
        cur.execute(sql, params)
        db.commit()
        return cur.lastrowid
    except Exception:
        db.rollback()
        raise


# ------------------------------------------------------------ centros
def listar_centros():
    return _leer("SELECT idCentro, nombreCentro FROM centroformacion ORDER BY idCentro")


def centro_unico():
    """El sistema trabaja con 1 solo centro: se toma el primero."""
    centros = listar_centros()
    if not centros:
        raise ValueError("No hay centros de formación. Ejecute basedatos.sql.")
    return centros[0]


# ------------------------------------------------------------ programas
def _programa(fila):
    return ProgramaFormacion(fila[1], fila[2], fila[3], id=fila[0])


def guardar_programa(p: ProgramaFormacion) -> int:
    if buscar_programa(p.codigo):
        raise ValueError(f"Ya existe un programa con el código {p.codigo}.")
    p.id = _ejecutar(
        "INSERT INTO programa (codigo, nombrePrograma, modalidad, idCentro_FK) "
        "VALUES (%s, %s, %s, %s)", (p.codigo, p.nombre, p.modalidad, centro_unico()[0]))
    return p.id


def listar_programas():
    filas = _leer("SELECT idPrograma, codigo, nombrePrograma, modalidad FROM programa "
                  "WHERE codigo IS NOT NULL ORDER BY codigo")
    return [_programa(f) for f in filas]


def buscar_programa(codigo):
    filas = _leer("SELECT idPrograma, codigo, nombrePrograma, modalidad FROM programa "
                  "WHERE codigo = %s", (codigo,))
    return _programa(filas[0]) if filas else None


# ------------------------------------------------------------ registros calificados
_SQL_REGISTRO = (
    "SELECT r.idRegistro, p.idPrograma, p.codigo, p.nombrePrograma, p.modalidad, "
    "r.fecha_inicio, c.nombreCentro, r.idCentro_FK, r.estado "
    "FROM registro_calificado r "
    "JOIN programa p ON p.idPrograma = r.idPrograma_FK "
    "JOIN centroformacion c ON c.idCentro = r.idCentro_FK ")


def _registro(f):
    prog = ProgramaFormacion(f[2], f[3], f[4], id=f[1])
    return RegistroCalificado(prog, f[5], centro=f[6], centro_id=f[7], id=f[0], estado=f[8])


def guardar_registro(reg: RegistroCalificado, usuario_id=None, anterior_id=None) -> int:
    centro = centro_unico()
    if reg.centro_id is None:
        reg.centro_id, reg.centro = centro
    reg.id = _ejecutar(
        "INSERT INTO registro_calificado (idPrograma_FK, idCentro_FK, fecha_inicio, fecha_final, "
        "fecha_renovacion, fecha_autoevaluacion_1, fecha_autoevaluacion_2, fecha_autoevaluacion_3, "
        "estado, idRegistroAnterior_FK, creado_por) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,'Vigente',%s,%s)",
        (reg.programa.id, reg.centro_id, reg.fecha_inicio, reg.fecha_final, reg.fecha_renovacion,
         reg.fecha_autoevaluacion_1, reg.fecha_autoevaluacion_2, reg.fecha_autoevaluacion_3,
         anterior_id, usuario_id))
    return reg.id


def listar_registros(estado=None):
    if estado:
        filas = _leer(_SQL_REGISTRO + "WHERE r.estado = %s ORDER BY r.idRegistro", (estado,))
    else:
        filas = _leer(_SQL_REGISTRO + "ORDER BY r.idRegistro")
    return [_registro(f) for f in filas]


def buscar_registro(registro_id):
    filas = _leer(_SQL_REGISTRO + "WHERE r.idRegistro = %s", (registro_id,))
    return _registro(filas[0]) if filas else None


def registro_vigente_de(programa_id):
    filas = _leer("SELECT idRegistro FROM registro_calificado "
                  "WHERE idPrograma_FK = %s AND estado = 'Vigente'", (programa_id,))
    return filas[0][0] if filas else None


def renovar_registro(registro_id, usuario_id=None) -> RegistroCalificado:
    """Renovación: el nuevo registro empieza cuando termina el anterior."""
    viejo = buscar_registro(registro_id)
    if viejo is None:
        raise ValueError("El registro calificado no existe.")
    if viejo.estado != "Vigente":
        raise ValueError("Solo se puede renovar un registro calificado vigente.")
    nuevo = RegistroCalificado(viejo.programa, viejo.fecha_renovacion,
                               centro=viejo.centro, centro_id=viejo.centro_id)
    guardar_registro(nuevo, usuario_id, anterior_id=viejo.id)
    _ejecutar("UPDATE registro_calificado SET estado = 'Renovado' WHERE idRegistro = %s", (viejo.id,))
    return nuevo


# ------------------------------------------------------------ condiciones e ítems
def listar_condiciones():
    return _leer("SELECT idCondicion, nombreCondicion FROM condicion ORDER BY idCondicion")


def listar_items(condicion_id=None):
    if condicion_id:
        return _leer("SELECT idItem, nombre_item, idCondicion_FK FROM items "
                     "WHERE idCondicion_FK = %s ORDER BY idItem", (condicion_id,))
    return _leer("SELECT idItem, nombre_item, idCondicion_FK FROM items ORDER BY idItem")


def guardar_condicion(nombre):
    if not nombre.strip():
        raise ValueError("El nombre es obligatorio.")
    return _ejecutar("INSERT INTO condicion (nombreCondicion) VALUES (%s)", (nombre.strip(),))


def guardar_item(nombre, condicion_id):
    if not nombre.strip():
        raise ValueError("El nombre es obligatorio.")
    try:
        return _ejecutar("INSERT INTO items (nombre_item, idCondicion_FK) VALUES (%s, %s)",
                         (nombre.strip(), condicion_id))
    except Exception as e:
        raise ValueError(f"No se pudo guardar el ítem (¿ya existe?): {e}")


# ------------------------------------------------------------ autoevaluaciones
def crear_evaluacion(registro_id) -> int:
    """Crea la autoevaluación copiando los datos del registro calificado
    (programa y centro) y le agrega todos los ítems de todas las condiciones."""
    reg = buscar_registro(registro_id)
    if reg is None:
        raise ValueError("El registro calificado no existe.")
    if reg.estado != "Vigente":
        raise ValueError("Solo se crean autoevaluaciones de registros vigentes.")
    abierta = _leer("SELECT idEvaluacion FROM evaluacion WHERE idRegistro_FK = %s "
                    "AND estadoEvaluacion = %s", (registro_id, ESTADO_EN_PROCESO))
    if abierta:
        raise ValueError(f"Ya hay una autoevaluación en proceso (N° {abierta[0][0]}) para este registro.")
    try:
        cur.execute(
            "INSERT INTO evaluacion (estadoEvaluacion, fecha_creacion, idPrograma_FK, idCentro_FK, "
            "idRegistro_FK) VALUES (%s, CURDATE(), %s, %s, %s)",
            (ESTADO_EN_PROCESO, reg.programa.id, reg.centro_id, registro_id))
        eval_id = cur.lastrowid
        cur.execute(
            "INSERT INTO evaluacion_item (idEvaluacion_FK, idItem_FK, calificacion_promedio, "
            "porcentaje, cantidad_evaluadores) SELECT %s, idItem, 0, 0, 0 FROM items", (eval_id,))
        db.commit()
        return eval_id
    except Exception:
        db.rollback()
        raise


def sincronizar_items(eval_id):
    """Agrega a la autoevaluación los ítems nuevos creados después."""
    _ejecutar(
        "INSERT IGNORE INTO evaluacion_item (idEvaluacion_FK, idItem_FK, calificacion_promedio, "
        "porcentaje, cantidad_evaluadores) SELECT %s, idItem, 0, 0, 0 FROM items", (eval_id,))


def buscar_evaluacion(eval_id):
    filas = _leer("SELECT idEvaluacion, estadoEvaluacion FROM evaluacion WHERE idEvaluacion = %s",
                  (eval_id,))
    return filas[0] if filas else None


def listar_evaluaciones(evaluador_id=None, estado=None):
    """Filas: (id, código, programa, centro, fecha, estado, evaluadores)."""
    sql = (
        "SELECT e.idEvaluacion, p.codigo, p.nombrePrograma, c.nombreCentro, e.fecha_creacion, "
        "e.estadoEvaluacion, "
        "(SELECT GROUP_CONCAT(CONCAT(u.nombre,' ',u.apellidos) SEPARATOR ', ') "
        " FROM asignacion_evaluador a JOIN usuarios u ON u.id = a.usuario_id "
        " WHERE a.idEvaluacion_FK = e.idEvaluacion) "
        "FROM evaluacion e JOIN programa p ON p.idPrograma = e.idPrograma_FK "
        "JOIN centroformacion c ON c.idCentro = e.idCentro_FK WHERE 1=1 ")
    params = []
    if evaluador_id:
        sql += ("AND EXISTS (SELECT 1 FROM asignacion_evaluador a WHERE "
                "a.idEvaluacion_FK = e.idEvaluacion AND a.usuario_id = %s) ")
        params.append(evaluador_id)
    if estado:
        sql += "AND e.estadoEvaluacion = %s "
        params.append(estado)
    return _leer(sql + "ORDER BY e.idEvaluacion", tuple(params))


def items_de_evaluacion(eval_id, condicion_id=None):
    """Filas: (idEvaluacionItem, ítem, condición, promedio, %, #evaluadores, #evidencias)."""
    sincronizar_items(eval_id)
    sql = (
        "SELECT ei.idEvaluacionItem, i.nombre_item, c.nombreCondicion, ei.calificacion_promedio, "
        "ei.porcentaje, ei.cantidad_evaluadores, "
        "(SELECT COUNT(*) FROM evidencia ev WHERE ev.idEvaluacionItem_FK = ei.idEvaluacionItem) "
        "FROM evaluacion_item ei JOIN items i ON i.idItem = ei.idItem_FK "
        "JOIN condicion c ON c.idCondicion = i.idCondicion_FK WHERE ei.idEvaluacion_FK = %s ")
    params = [eval_id]
    if condicion_id:
        sql += "AND c.idCondicion = %s "
        params.append(condicion_id)
    return _leer(sql + "ORDER BY ei.idEvaluacionItem", tuple(params))


# ------------------------------------------------------------ evaluadores
def listar_evaluadores():
    return _leer("SELECT u.id, u.nombre, u.apellidos, u.email FROM usuarios u "
                 "JOIN usuario_rol_calidad r ON r.usuario_id = u.id AND r.rol = 'Evaluador' "
                 "ORDER BY u.nombre")


def asignar_evaluador(eval_id, usuario_id):
    if buscar_evaluacion(eval_id) is None:
        raise ValueError("La autoevaluación no existe.")
    if usuario_id not in [e[0] for e in listar_evaluadores()]:
        raise ValueError("El usuario no tiene el rol Evaluador.")
    cur.execute("INSERT IGNORE INTO asignacion_evaluador (idEvaluacion_FK, usuario_id) VALUES (%s,%s)",
                (eval_id, usuario_id))
    db.commit()
    return cur.rowcount


def esta_asignado(eval_id, usuario_id):
    return bool(_leer("SELECT 1 FROM asignacion_evaluador WHERE idEvaluacion_FK = %s "
                      "AND usuario_id = %s", (eval_id, usuario_id)))


# ------------------------------------------------------------ calificación
def calificar_item(ei_id, usuario_id, calificacion, observacion=None):
    if not CALIFICACION_MIN <= calificacion <= CALIFICACION_MAX:
        raise ValueError(f"La calificación debe estar entre {CALIFICACION_MIN} y {CALIFICACION_MAX}.")
    fila = _leer("SELECT ei.idEvaluacion_FK, e.estadoEvaluacion FROM evaluacion_item ei "
                 "JOIN evaluacion e ON e.idEvaluacion = ei.idEvaluacion_FK "
                 "WHERE ei.idEvaluacionItem = %s", (ei_id,))
    if not fila:
        raise ValueError("El ítem no existe.")
    eval_id, estado = fila[0]
    if estado != ESTADO_EN_PROCESO:
        raise ValueError("La autoevaluación ya no está en proceso.")
    if not esta_asignado(eval_id, usuario_id):
        raise ValueError("No eres evaluador de esta autoevaluación.")
    try:
        cur.execute(
            "INSERT INTO calificacion_evaluador (idEvaluacionItem_FK, usuario_id, calificacion, observacion) "
            "VALUES (%s,%s,%s,%s) ON DUPLICATE KEY UPDATE calificacion = VALUES(calificacion), "
            "observacion = VALUES(observacion), fecha = NOW()",
            (ei_id, usuario_id, calificacion, observacion))
        cur.execute("SELECT AVG(calificacion), COUNT(*) FROM calificacion_evaluador "
                    "WHERE idEvaluacionItem_FK = %s", (ei_id,))
        promedio, cantidad = cur.fetchone()
        promedio = round(float(promedio), 2)
        cur.execute(
            "UPDATE evaluacion_item SET calificacion_promedio = %s, porcentaje = %s, "
            "cantidad_evaluadores = %s, observacion = COALESCE(%s, observacion) "
            "WHERE idEvaluacionItem = %s",
            (promedio, round(promedio / CALIFICACION_MAX * 100, 2), cantidad, observacion, ei_id))
        db.commit()
        return promedio
    except Exception:
        db.rollback()
        raise


# ------------------------------------------------------------ evidencias
def listar_areas():
    return _leer("SELECT idArea, nombreArea FROM area ORDER BY idArea")


def listar_tipos_evidencia():
    return _leer("SELECT idTipoEvidencia, nombreTipo FROM tipoevidencia ORDER BY idTipoEvidencia")


def guardar_evidencia(ei_id, area_id, tipo_id, nombre_archivo, ruta, descripcion, usuario_id):
    fila = _leer("SELECT ei.idItem_FK, e.estadoEvaluacion FROM evaluacion_item ei "
                 "JOIN evaluacion e ON e.idEvaluacion = ei.idEvaluacion_FK "
                 "WHERE ei.idEvaluacionItem = %s", (ei_id,))
    if not fila:
        raise ValueError("El ítem no existe.")
    if fila[0][1] != ESTADO_EN_PROCESO:
        raise ValueError("La autoevaluación ya no está en proceso.")
    if not descripcion.strip():
        raise ValueError("La descripción es obligatoria.")
    return _ejecutar(
        "INSERT INTO evidencia (idEvaluacionItem_FK, idItem_FK, idArea_FK, idTipoEvidencia_FK, "
        "nombre_archivo, ruta_archivo, fecha_carga, usuario_id, descripcion) "
        "VALUES (%s,%s,%s,%s,%s,%s,CURDATE(),%s,%s)",
        (ei_id, fila[0][0], area_id, tipo_id, nombre_archivo[:150], ruta[:250], usuario_id,
         descripcion.strip()[:500]))


def evidencias_de(ei_id):
    """Filas: (id, archivo, ruta, fecha, tipo, área, descripción, subida por)."""
    return _leer(
        "SELECT ev.idEvidencia, ev.nombre_archivo, ev.ruta_archivo, ev.fecha_carga, t.nombreTipo, "
        "a.nombreArea, ev.descripcion, COALESCE(CONCAT(u.nombre,' ',u.apellidos),'-') "
        "FROM evidencia ev JOIN tipoevidencia t ON t.idTipoEvidencia = ev.idTipoEvidencia_FK "
        "JOIN area a ON a.idArea = ev.idArea_FK LEFT JOIN usuarios u ON u.id = ev.usuario_id "
        "WHERE ev.idEvaluacionItem_FK = %s ORDER BY ev.idEvidencia", (ei_id,))


# ------------------------------------------------------------ cierre y resultados
def resumen_evaluacion(eval_id):
    """Filas por condición: (condición, promedio, ítems, ítems calificados)."""
    return _leer(
        "SELECT c.nombreCondicion, ROUND(AVG(CASE WHEN ei.cantidad_evaluadores > 0 "
        "THEN ei.calificacion_promedio END), 2), COUNT(*), SUM(ei.cantidad_evaluadores > 0) "
        "FROM evaluacion_item ei JOIN items i ON i.idItem = ei.idItem_FK "
        "JOIN condicion c ON c.idCondicion = i.idCondicion_FK "
        "WHERE ei.idEvaluacion_FK = %s GROUP BY c.idCondicion, c.nombreCondicion "
        "ORDER BY c.idCondicion", (eval_id,))


def finalizar_evaluacion(eval_id):
    sincronizar_items(eval_id)
    pendientes = _leer("SELECT COUNT(*) FROM evaluacion_item WHERE idEvaluacion_FK = %s "
                       "AND cantidad_evaluadores = 0", (eval_id,))[0][0]
    if pendientes:
        raise ValueError(f"Faltan {pendientes} ítems por calificar.")
    _ejecutar("UPDATE evaluacion SET estadoEvaluacion = %s WHERE idEvaluacion = %s",
              (ESTADO_FINALIZADA, eval_id))


def promedio_general(eval_id):
    filas = _leer("SELECT AVG(calificacion_promedio) FROM evaluacion_item "
                  "WHERE idEvaluacion_FK = %s AND cantidad_evaluadores > 0", (eval_id,))
    return round(float(filas[0][0]), 2) if filas and filas[0][0] is not None else None
