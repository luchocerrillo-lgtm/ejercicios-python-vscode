from io import open
import pathlib
import shutil
import os

# Ruta absoluta
ruta = str(pathlib.Path().absolute()) + "/fichero_texto.txt"

# Abrir y escribir archivo
archivo = open(ruta, "a+")
archivo.write("Soy un texto metido desde Python\n")
archivo.close()

# Leer archivo completo
archivo_lectura = open(ruta, "r")
contenido = archivo_lectura.read()
print(contenido)
archivo_lectura.close()

# Leer archivo y guardar en lista
archivo_lectura = open(ruta, "r")
lista = archivo_lectura.readlines()
archivo_lectura.close()

for frase in lista:
    print("- " + frase.upper())

# Copiar archivo
ruta_copiada = str(pathlib.Path().absolute()) + "/fichero_copiado.txt"
shutil.copyfile(ruta, ruta_copiada)

# Mover / Renombrar archivo
ruta_nueva = str(pathlib.Path().absolute()) + "/fichero_copiado_NUEVO.txt"
shutil.move(ruta_copiada, ruta_nueva)

# Eliminar archivo
if os.path.isfile(ruta_nueva):
    os.remove(ruta_nueva)
