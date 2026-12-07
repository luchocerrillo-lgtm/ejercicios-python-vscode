class Vehiculo:
    color = "Rojo"
    marca = "Ferrari"
    modelo = "Aventador"
    velocidad = 300
    caballaje = 500
    plazas = 2

    # Métodos (Getters y Setters)
    def setColor(self, color):
        self.color = color

    def getColor(self):
        return self.color

    def setModelo(self, modelo):
        self.modelo = modelo

    def getModelo(self):
        return self.modelo

    def acelerar(self):
        self.velocidad += 1

    def frenar(self):
        self.velocidad -= 1

    def getVelocidad(self):
        return self.velocidad

# Instanciar objeto 1
vehiculo = Vehiculo()
vehiculo.setColor("Amarillo")
vehiculo.setModelo("Murciélago")
vehiculo.acelerar()
vehiculo.acelerar()
vehiculo.frenar()

print("VEHÍCULO 1:", vehiculo.marca, vehiculo.getModelo(), vehiculo.getColor(), "Velocidad:", vehiculo.getVelocidad())

# Instanciar objeto 2
vehiculo2 = Vehiculo()
vehiculo2.setColor("Verde")
vehiculo2.setModelo("Gallardo")
print("VEHÍCULO 2:", vehiculo2.marca, vehiculo2.getModelo(), vehiculo2.getColor())
