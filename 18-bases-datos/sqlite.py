import sqlite3

conexion = sqlite3.connect('pruebas.db')
cursor = conexion.cursor()

# Crear tabla
cursor.execute("""
CREATE TABLE IF NOT EXISTS productos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo VARCHAR(255),
    descripcion TEXT,
    precio INT(255)
);
""")
conexion.commit()

# Borrar registros previos para limpiar
cursor.execute("DELETE FROM productos")
conexion.commit()

# Insertar muchos registros
productos = [
    ("Portátil", "Buen PC de 15 pulgadas", 700000),
    ("Teléfono móvil", "Buen teléfono", 1400000),
    ("Placa base", "Buena placa", 800000),
    ("Tablet", "Buena tablet", 500000),
]
cursor.executemany("INSERT INTO productos VALUES (null, ?, ?, ?)", productos)
conexion.commit()

# Actualizar registro
cursor.execute("UPDATE productos SET precio = 600000 WHERE precio = 500000")
conexion.commit()

# Listar registros con condición
cursor.execute("SELECT * FROM productos WHERE precio <= 1000000;")
productos_lista = cursor.fetchall()

for producto in productos_lista:
    print("ID:", producto[0], "| Título:", producto[1], "| Precio:", producto[3])

conexion.close()
