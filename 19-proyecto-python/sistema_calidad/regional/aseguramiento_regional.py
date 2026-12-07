"""Aseguramiento de la calidad - Nivel Regional.
Agregar registro calificado, renovar, crear autoevaluación (copia los datos del
registro), diligenciar el formulario por condiciones, guardar evidencia y
asignar evaluador."""
import os
import shutil
from datetime import date

from sistema_calidad.config import RUTA_EVIDENCIAS
from sistema_calidad.modelos.registro_calificado import RegistroCalificado
from sistema_calidad.nacional.aseguramiento_nacional import alistar_programas
from sistema_calidad.regional.config import TITULO
from sistema_calidad.servicios import almacen
from sistema_calidad.servicios.config import ESTADO_EN_PROCESO
from sistema_calidad.utilidades.entradas import pedir_fecha, pedir_id
from sistema_calidad.utilidades.pantalla import (
    mostrar_evaluaciones, mostrar_items, mostrar_resumen)


# ---------------------------------------------------------------- lógica
def agregar_registro_calificado(codigo_programa: str, fecha_inicio: date,
                                usuario_id=None) -> RegistroCalificado:
    programa = almacen.buscar_programa(codigo_programa)
    if programa is None:
        raise ValueError("El programa de formación no existe.")
    if almacen.registro_vigente_de(programa.id):
        raise ValueError("El programa ya tiene un registro calificado vigente. Use «Renovar».")
    registro = RegistroCalificado(programa, fecha_inicio)
    almacen.guardar_registro(registro, usuario_id)
    return almacen.buscar_registro(registro.id)


def guardar_archivo_evidencia(origen: str):
    """Si 'origen' es un archivo real se copia a la carpeta de evidencias;
    si no existe, la evidencia se SIMULA (solo se guarda el nombre)."""
    if os.path.isfile(origen):
        os.makedirs(RUTA_EVIDENCIAS, exist_ok=True)
        destino = os.path.join(RUTA_EVIDENCIAS, os.path.basename(origen))
        if os.path.abspath(origen) != os.path.abspath(destino):
            shutil.copy2(origen, destino)
        return os.path.basename(origen), os.path.join("evidencias", os.path.basename(origen)), False
    nombre = os.path.basename(origen.strip()) or "evidencia_simulada.pdf"
    return nombre, "evidencias/simulado/" + nombre, True


# ---------------------------------------------------------------- menús
def _elegir_evaluacion(estado=None):
    filas = almacen.listar_evaluaciones(estado=estado)
    if not filas:
        print("No hay autoevaluaciones.")
        return None
    mostrar_evaluaciones(filas)
    return pedir_id("N° de autoevaluación (Enter para cancelar): ", [f[0] for f in filas])


def _agregar_registro(usuario):
    programas = alistar_programas()
    if not programas:
        print("Primero suba programas desde el nivel nacional.")
        return
    print("\n".join(map(str, programas)))
    codigo = input("Código del programa: ").strip()
    try:
        reg = agregar_registro_calificado(codigo, pedir_fecha(), usuario[0])
        print("\n✅ Registro calificado guardado (fechas calculadas):\n" + reg.resumen())
    except ValueError as e:
        print("Error:", e)


def _ver_registros():
    registros = almacen.listar_registros()
    if not registros:
        print("Sin registros calificados.")
    for r in registros:
        print("\n" + r.resumen())


def _renovar(usuario):
    vigentes = almacen.listar_registros("Vigente")
    if not vigentes:
        print("No hay registros vigentes para renovar.")
        return
    for r in vigentes:
        print(f"  N° {r.id} · {r.programa} · vence {r.fecha_final}")
    rid = pedir_id("N° del registro a renovar (Enter para cancelar): ", [r.id for r in vigentes])
    if rid:
        try:
            nuevo = almacen.renovar_registro(rid, usuario[0])
            print("\n✅ Registro renovado. Nuevo registro:\n" + almacen.buscar_registro(nuevo.id).resumen())
        except ValueError as e:
            print("Error:", e)


def _crear_autoevaluacion():
    vigentes = almacen.listar_registros("Vigente")
    if not vigentes:
        print("Primero agregue un registro calificado.")
        return
    for r in vigentes:
        print(f"  N° {r.id} · {r.programa} · inicio {r.fecha_inicio}")
    rid = pedir_id("N° del registro (Enter para cancelar): ", [r.id for r in vigentes])
    if rid:
        try:
            eid = almacen.crear_evaluacion(rid)
            n = len(almacen.items_de_evaluacion(eid))
            print(f"✅ Autoevaluación N° {eid} creada con los datos del registro y {n} ítems por diligenciar.")
        except ValueError as e:
            print("Error:", e)


def _subir_evidencia(usuario, ei_id):
    areas = almacen.listar_areas()
    tipos = almacen.listar_tipos_evidencia()
    print("Áreas: " + " · ".join(f"{a[0]}={a[1]}" for a in areas))
    area = pedir_id("Área (Enter para cancelar): ", [a[0] for a in areas])
    if not area:
        return
    print("Tipos: " + " · ".join(f"{t[0]}={t[1]}" for t in tipos))
    tipo = pedir_id("Tipo de evidencia (Enter para cancelar): ", [t[0] for t in tipos])
    if not tipo:
        return
    origen = input("Ruta del archivo (si no existe, se simula la subida): ").strip()
    nombre, ruta, simulada = guardar_archivo_evidencia(origen)
    descripcion = input("Descripción de la evidencia: ")
    try:
        almacen.guardar_evidencia(ei_id, area, tipo, nombre, ruta, descripcion, usuario[0])
        print(f"✅ Evidencia guardada{' (simulada)' if simulada else ''}: {ruta}")
    except ValueError as e:
        print("Error:", e)


def _diligenciar(usuario):
    """Formulario con condiciones: elegir condición → ítem → guardar evidencia."""
    eid = _elegir_evaluacion(ESTADO_EN_PROCESO)
    if not eid:
        return
    while True:
        condiciones = almacen.listar_condiciones()
        print("\nCondiciones:")
        for cid, nombre in condiciones:
            print(f"  {cid}. {nombre}")
        cid = pedir_id("Condición (Enter para volver): ", [c[0] for c in condiciones])
        if not cid:
            return
        items = almacen.items_de_evaluacion(eid, cid)
        print()
        mostrar_items(items)
        ei = pedir_id("N° del ítem para subir evidencia (Enter para volver): ", [i[0] for i in items])
        if ei:
            for e in almacen.evidencias_de(ei):
                print(f"   · {e[1]} ({e[4]}, {e[5]}) {e[3]} - {e[6]}")
            _subir_evidencia(usuario, ei)


def _asignar_evaluador():
    eid = _elegir_evaluacion(ESTADO_EN_PROCESO)
    if not eid:
        return
    evaluadores = almacen.listar_evaluadores()
    if not evaluadores:
        print("No hay usuarios con rol Evaluador.")
        return
    for e in evaluadores:
        print(f"  {e[0]}. {e[1]} {e[2]} ({e[3]})")
    uid = pedir_id("N° del evaluador (Enter para cancelar): ", [e[0] for e in evaluadores])
    if uid:
        try:
            ok = almacen.asignar_evaluador(eid, uid)
            print("✅ Evaluador asignado." if ok else "Ese evaluador ya estaba asignado.")
        except ValueError as e:
            print("Error:", e)


def _resultados():
    eid = _elegir_evaluacion()
    if not eid:
        return
    mostrar_resumen(almacen.resumen_evaluacion(eid), almacen.promedio_general(eid))
    estado = almacen.buscar_evaluacion(eid)[1]
    if estado == ESTADO_EN_PROCESO and input("\n¿Finalizar esta autoevaluación? (s/n): ").strip().lower() == "s":
        try:
            almacen.finalizar_evaluacion(eid)
            print("✅ Autoevaluación finalizada.")
        except ValueError as e:
            print("Error:", e)


def menu_regional(usuario):
    acciones = {
        "1": lambda: _agregar_registro(usuario),
        "2": _ver_registros,
        "3": lambda: _renovar(usuario),
        "4": _crear_autoevaluacion,
        "5": lambda: mostrar_evaluaciones(almacen.listar_evaluaciones()),
        "6": lambda: _diligenciar(usuario),
        "7": _asignar_evaluador,
        "8": _resultados,
    }
    while True:
        print(f"\n--- {TITULO} ---")
        print("1. Agregar registro calificado")
        print("2. Ver registros calificados")
        print("3. Renovar registro calificado")
        print("4. Crear autoevaluación (desde un registro)")
        print("5. Alistar autoevaluaciones")
        print("6. Diligenciar autoevaluación y subir evidencia")
        print("7. Asignar evaluador")
        print("8. Ver resultados / finalizar")
        print("0. Volver")
        op = input("Opción: ").strip()
        if op == "0":
            break
        accion = acciones.get(op)
        if accion:
            accion()
        else:
            print("❌ Opción no válida.")
