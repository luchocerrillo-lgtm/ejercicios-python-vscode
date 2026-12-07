cantantes = ['2pac', 'Drake', 'Julio Iglesias', 'David Bisbal']
numeros = [1, 2, 5, 8, 3, 4]

# Ordenar
numeros.sort()
print("Ordenados:", numeros)

# Añadir elementos
cantantes.append("Don Omar")
cantantes.insert(1, "Tito Nieves")
print("Añadidos:", cantantes)

# Eliminar elementos
cantantes.pop(1)
cantantes.remove("Don Omar")
print("Eliminados:", cantantes)

# Dar la vuelta
numeros.reverse()
print("Al revés:", numeros)

# Buscar dentro de una lista
print("¿Está Drake?:", 'Drake' in cantantes)

# Contar elementos y apariciones
print("Total cantantes:", len(cantantes))
numeros.append(8)
print("Veces que aparece el 8:", numeros.count(8))

# Unir listas
cantantes.extend(numeros)
print("Listas unidas:", cantantes)
