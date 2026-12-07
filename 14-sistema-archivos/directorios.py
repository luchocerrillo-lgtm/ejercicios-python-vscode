import os

# Crear carpeta si no existe
if not os.path.isdir("./mi_carpeta"):
    os.mkdir("./mi_carpeta")
    print("Directorio creado")
else:
    print("Ya existe el directorio")

# Eliminar carpeta
if os.path.isdir("./mi_carpeta"):
    os.rmdir("./mi_carpeta")
    print("Directorio eliminado")
