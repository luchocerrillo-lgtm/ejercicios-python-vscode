from vehiculo import Vehiculo

carro = Vehiculo("Amarillo", "Renault", "Clio", 150, 200, 4)
carro1 = Vehiculo("Verde", "Seat", "Panda", 240, 200, 4)
carro2 = Vehiculo("Azul", "Citroen", "Xsara", 100, 180, 4)
carro3 = Vehiculo("Rojo", "Mercedes", "Clase A", 350, 400, 4)

print(carro.getInfo())
print(carro1.getInfo())

# Detectar tipado
if type(carro3) == Vehiculo:
    print("\nEs un objeto correcto !!")
else:
    print("\nNo es un objeto correcto")

# Visibilidad
print(carro.soy_publico)
print(carro.getPrivado())
