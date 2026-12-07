"""Revisa la conexión y los datos:  python main.py  (desde servicios/)"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from sistema_calidad.servicios import almacen


def main():
    print("✅ Conexión a la base de datos correcta\n")
    print("Centros:", almacen.listar_centros())
    print("Programas:", len(almacen.listar_programas()))
    print("Registros calificados:", len(almacen.listar_registros()))
    print("Condiciones:", len(almacen.listar_condiciones()), "· Ítems:", len(almacen.listar_items()))
    print("Autoevaluaciones:", len(almacen.listar_evaluaciones()))
    print("Evaluadores:", [f"{e[1]} {e[2]}" for e in almacen.listar_evaluadores()])


if __name__ == "__main__":
    main()
