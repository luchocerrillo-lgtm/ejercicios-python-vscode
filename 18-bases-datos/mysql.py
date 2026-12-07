import mysql.connector

# Conexión inicial para crear la BD
database = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd=""
)
cursor = database.cursor(buffered=True)

cursor.execute("CREATE DATABASE IF NOT EXISTS master_python")
cursor.execute("USE master_python")

# Crear tabla
cursor.execute("""
CREATE TABLE IF NOT EXISTS vehiculos(
    id INT(10) AUTO_INCREMENT NOT NULL,
    marca VARCHAR(40) NOT NULL,
    modelo VARCHAR(40) NOT NULL,
    precio FLOAT(10,2) NOT NULL,
    CONSTRAINT pk_vehiculo PRIMARY KEY(id)
)
""")

# Insertar registros masivos
carros = [
    ('Seat', 'Ibiza', 5000),
    ('Renault', 'Clio', 15000),
    ('Citroen', 'Saxo', 2000),
    ('Mercedes', 'Clase C', 35000)
]
cursor.executemany("INSERT INTO vehiculos VALUES (null, %s, %s, %s)", carros)
database.commit()

# Actualizar
cursor.execute("UPDATE vehiculos SET modelo = 'León' WHERE marca = 'Seat'")
database.commit()

# Eliminar
cursor.execute("DELETE FROM vehiculos WHERE marca = 'Mercedes'")
database.commit()

# Listar todos
cursor.execute("SELECT * FROM vehiculos")
result = cursor.fetchall()

print("\n--- TODOS MIS CARROS ---")
for carro in result:
    print(carro)
