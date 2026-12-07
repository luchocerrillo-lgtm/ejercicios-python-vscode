# Proyecto 19 – Python + MySQL (master_python)

## 1. Base de datos
Ejecuta `basedatos.sql` completo en HeidiSQL/phpMyAdmin (se puede repetir sin duplicar datos).
Contiene las 3 partes: usuarios/notas/SENA, autoevaluación y **calidad** (tablas de `base_datos.sql`
de registrocalificado_fin + las de tus apuntes: `registro_calificado`, `usuario_rol_calidad`,
`asignacion_evaluador`, `calificacion_evaluador`).

Conexión: `usuarios/config.py` (root, sin clave, base `master_python`; o variables DB_HOST, DB_USER, DB_PASSWORD, DB_NAME).
Requisito: `pip install mysql-connector-python`

## 2. Ejecutar
- Todo el programa: `python main.py` (login → opción 6 = sistema de calidad por roles)
- Cada carpeta por separado: `cd carpeta` → `python main.py`
  (usuarios, notas, autoevaluacion, roles, sistema_calidad, y dentro de sistema_calidad:
  nacional, regional, evaluador, modelos, utilidades, servicios). Cada una tiene su `config.py`.

## 3. Usuarios de prueba (contraseña `Calidad2026`)
| Correo | Rol |
|---|---|
| calidad.nacional@sena.edu.co | Aseguramiento Nacional |
| calidad.regional@sena.edu.co | Aseguramiento Regional |
| evaluador@sena.edu.co | Evaluador |
| calidad.todos@sena.edu.co | los tres (elige con cuál entrar) |

## 4. Apuntes → código
| Apunte | Dónde está |
|---|---|
| 1) Aseguramiento Nacional: subir/alistar programas (código, nombre, modalidad) | `sistema_calidad/nacional` |
| Aseguramiento Regional: agregar registro calificado, fechas calculadas (7 años, 367 días, 2,5 y 5 años) | `sistema_calidad/regional`, `modelos`, `utilidades/fechas.py` |
| 2) Crear autoevaluación (copia datos del registro), formulario con condiciones, guardar evidencia | `regional` → opciones 4 y 6 |
| Simular que se suba evidencia | si la ruta no existe se guarda simulada; si existe se copia a `sistema_calidad/evidencias/` |
| Asignar el evaluador | `regional` opción 7; el evaluador califica en `evaluador` |
| 1 solo centro | `almacen.centro_unico()` (Centro Agropecuario) |
| 3) Renovación del registro calificado | `regional` opción 3 |
| Se puede entrar por uno de los roles | `roles/` y `sistema_calidad/main.py` |
