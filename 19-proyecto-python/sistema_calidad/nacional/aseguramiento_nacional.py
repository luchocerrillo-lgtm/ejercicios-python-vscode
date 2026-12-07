"""1) Rol Aseguramiento de la Calidad - Nivel Nacional.
Sistemas de información: programas de formación, condiciones/ítems y roles."""
from sistema_calidad.modelos.programa_formacion import ProgramaFormacion
from sistema_calidad.servicios import almacen
from sistema_calidad.nacional.config import TITULO
from sistema_calidad.utilidades.entradas import pedir_id
from roles import roles as gestor_roles
from roles.config import ROLES_CALIDAD


def subir_programa(codigo: str, nombre: str, modalidad: str) -> ProgramaFormacion:
    """Subir programas de formación (código, nombre, modalidad)."""
    programa = ProgramaFormacion(codigo, nombre, modalidad)
    almacen.guardar_programa(programa)
    return programa


def alistar_programas() -> list:
    """Alistar programas de formación."""
    return almacen.listar_programas()


def _menu_condiciones():
    condiciones = almacen.listar_condiciones()
    print("\nCondiciones:")
    for cid, nombre in condiciones:
        print(f"  {cid}. {nombre}")
        for _, item, _ in almacen.listar_items(cid):
            print(f"       - {item}")
    print("\n1. Agregar condición\n2. Agregar ítem a una condición\n0. Volver")
    op = input("Opción: ").strip()
    try:
        if op == "1":
            almacen.guardar_condicion(input("Nombre de la condición: "))
            print("✅ Condición guardada.")
        elif op == "2":
            cid = pedir_id("N° de la condición: ", [c[0] for c in condiciones])
            if cid:
                almacen.guardar_item(input("Texto del ítem: "), cid)
                print("✅ Ítem guardado.")
    except ValueError as e:
        print("Error:", e)


def _menu_roles():
    email = input("Correo del usuario: ").strip()
    usuario = gestor_roles.buscar_usuario(email)
    if not usuario:
        print("⚠️  No existe un usuario con ese correo.")
        return
    actuales = gestor_roles.roles_de_usuario(usuario[0])
    print(f"{usuario[1]} {usuario[2]} · roles actuales: {', '.join(actuales) or 'ninguno'}")
    for i, rol in enumerate(ROLES_CALIDAD, start=1):
        print(f"  {i}. {rol}")
    n = pedir_id("Rol a asignar (Enter para cancelar): ", range(1, len(ROLES_CALIDAD) + 1))
    if n:
        gestor_roles.asignar_rol(usuario[0], ROLES_CALIDAD[n - 1])
        print("✅ Rol asignado.")


def menu_nacional(usuario=None):
    while True:
        print(f"\n--- {TITULO} ---")
        print("1. Subir programa de formación")
        print("2. Alistar programas de formación")
        print("3. Condiciones e ítems de la autoevaluación")
        print("4. Asignar roles a usuarios")
        print("0. Volver")
        op = input("Opción: ").strip()
        if op == "1":
            codigo = input("Código programa: ").strip()
            nombre = input("Nombre: ").strip()
            print("Modalidad: " + ", ".join(ProgramaFormacion.MODALIDADES))
            modalidad = input("Modalidad: ").strip().title()
            try:
                print("✅ Guardado:", subir_programa(codigo, nombre, modalidad))
            except ValueError as e:
                print("Error:", e)
        elif op == "2":
            lista = alistar_programas()
            print("\n".join(map(str, lista)) if lista else "Sin programas.")
        elif op == "3":
            _menu_condiciones()
        elif op == "4":
            _menu_roles()
        elif op == "0":
            break
