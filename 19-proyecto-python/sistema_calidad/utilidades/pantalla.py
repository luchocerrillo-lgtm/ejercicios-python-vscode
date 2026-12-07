"""Formato de listados para consola."""


def mostrar_evaluaciones(filas):
    if not filas:
        print("Sin autoevaluaciones.")
        return
    for f in filas:
        print(f"  N° {f[0]} · [{f[1]}] {f[2]} · {f[3]} · {f[4]} · {f[5]} "
              f"· Evaluadores: {f[6] or 'sin asignar'}")


def mostrar_items(filas):
    """Filas de almacen.items_de_evaluacion."""
    for f in filas:
        estado = f"{float(f[3]):.2f}/5 ({float(f[4]):.0f}%) por {f[5]} evaluador(es)" if f[5] else "sin calificar"
        print(f"  {f[0]:>4}. {f[1]}\n        {estado} · evidencias: {f[6]}")


def mostrar_resumen(filas, promedio):
    from autoevaluacion.evaluar import nivel
    print(f"\n{'Condición':<45}{'Promedio':<10}Calificados")
    for cond, prom, total, calif in filas:
        p = "-" if prom is None else f"{float(prom):.2f}"
        print(f"{cond:<45}{p:<10}{int(calif or 0)}/{total}")
    if promedio is not None:
        print(f"\nPromedio general: {promedio:.2f} → {nivel(promedio)}")
