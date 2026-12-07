# Definir listas
peliculas = ["Batman", "Spiderman", "El señor de los anillos"]
cantantes = list(('Maelo', 'Marc Anthony', 'Jennifer Lopez'))
years = list(range(2024, 2051))
variada = ["Victor", 30, 4.4, True, "Texto"]

# Índices
print(peliculas[1])      # Spiderman
print(peliculas[-2])     # Spiderman
print(peliculas[1:3])    # ['Spiderman', 'El señor de los anillos']
print(peliculas[1:])     # ['Spiderman', 'El señor de los anillos']

# Modificar elemento
peliculas[1] = "La gran estafa"

# Añadir elementos
peliculas.append("El Hobbit")

# Recorrer lista con bucle for
print("\n--- LISTADO DE PELÍCULAS ---")
for pelicula in peliculas:
    print(f"{peliculas.index(pelicula) + 1}. {pelicula}")

# Añadir películas dinámicamente con while
nueva_pelicula = ""
while nueva_pelicula != "parar":
    nueva_pelicula = input("Introduce una nueva película (o escribe 'parar'): ")
    if nueva_pelicula != "parar":
        peliculas.append(nueva_pelicula)

print("\n--- LISTADO ACTUALIZADO ---")
for pelicula in peliculas:
    print(f"{peliculas.index(pelicula) + 1}. {pelicula}")

# Listas multidimensionales
print("\n--- LISTADO DE CONTACTOS ---")
contactos = [
    ['Carlos', 'carlos@gmail.com'],
    ['Luis', 'luis@gmail.com'],
    ['Sandra', 'sandra@gmail.com']
]

for contacto in contactos:
    for elemento in contacto:
        if contacto.index(elemento) == 0:
            print("Nombre: " + elemento)
        else:
            print("Email: " + elemento)
    print("\n")
