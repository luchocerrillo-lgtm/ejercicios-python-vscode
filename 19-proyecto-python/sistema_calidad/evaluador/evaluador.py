"""Rol Evaluador: califica los ítems de las autoevaluaciones que le asignaron."""
from sistema_calidad.config import CALIFICACION_MAX, CALIFICACION_MIN
from sistema_calidad.evaluador.config import TITULO
from sistema_calidad.servicios import almacen
from sistema_calidad.servicios.config import ESTADO_EN_PROCESO
from sistema_calidad.utilidades.entradas import pedir_entero, pedir_id
from sistema_calidad.utilidades.pantalla import mostrar_evaluaciones, mostrar_items


def _mis_evaluaciones(usuario, estado=None):
    filas = almacen.listar_evaluaciones(evaluador_id=usuario[0], estado=estado)
    if not filas:
        print("No tienes autoevaluaciones asignadas.")
    return filas


def _calificar(usuario):
    filas = _mis_evaluaciones(usuario, ESTADO_EN_PROCESO)
    if not filas:
        return
    mostrar_evaluaciones(filas)
    eid = pedir_id("N° de autoevaluación (Enter para cancelar): ", [f[0] for f in filas])
    if not eid:
        return
    condiciones = almacen.listar_condiciones()
    for cid, nombre in condiciones:
        print(f"  {cid}. {nombre}")
    cid = pedir_id("Condición a calificar (Enter para cancelar): ", [c[0] for c in condiciones])
    if not cid:
        return
    for item in almacen.items_de_evaluacion(eid, cid):
        ei_id, nombre = item[0], item[1]
        print(f"\n{nombre}")
        for e in almacen.evidencias_de(ei_id):
            print(f"   evidencia: {e[1]} ({e[4]}) - {e[6]}")
        nota = pedir_entero(
            f"Calificación {CALIFICACION_MIN}-{CALIFICACION_MAX} (Enter para omitir): ",
            CALIFICACION_MIN, CALIFICACION_MAX)
        if nota is None:
            continue
        obs = input("Observación (opcional): ").strip() or None
        try:
            prom = almacen.calificar_item(ei_id, usuario[0], nota, obs)
            print(f"✅ Guardado. Promedio del ítem: {prom:.2f}")
        except ValueError as e:
            print("Error:", e)
            return


def _ver_items(usuario):
    filas = _mis_evaluaciones(usuario)
    if not filas:
        return
    mostrar_evaluaciones(filas)
    eid = pedir_id("N° de autoevaluación (Enter para cancelar): ", [f[0] for f in filas])
    if eid:
        mostrar_items(almacen.items_de_evaluacion(eid))


def menu_evaluador(usuario):
    while True:
        print(f"\n--- {TITULO} · {usuario[1]} {usuario[2]} ---")
        print("1. Ver mis autoevaluaciones asignadas")
        print("2. Calificar ítems por condición")
        print("3. Ver ítems y calificaciones de una autoevaluación")
        print("0. Volver")
        op = input("Opción: ").strip()
        if op == "1":
            mostrar_evaluaciones(_mis_evaluaciones(usuario))
        elif op == "2":
            _calificar(usuario)
        elif op == "3":
            _ver_items(usuario)
        elif op == "0":
            break
