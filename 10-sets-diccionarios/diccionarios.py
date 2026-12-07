# Diccionario simple (clave: valor)
persona = {
    "nombre": "Carlos",
    "apellidos": "Paz",
    "correo": "carlos@gmail.com"
}
print(persona["correo"])

# Lista con diccionarios
contactos = [
    {'nombre': 'Juan', 'email': 'juan@gmail.com'},
    {'nombre': 'Carlos', 'email': 'carlos@gmail.com'},
    {'nombre': 'Pedro', 'email': 'pedro@gmail.com'}
]

contactos[0]['nombre'] = "Juancito"

print("\n--- LISTADO DE CONTACTOS ---")
for contacto in contactos:
    print(f"Nombre del contacto: {contacto['nombre']}")
    print(f"Email del contacto: {contacto['email']}")
    print("-----------------------------------")
