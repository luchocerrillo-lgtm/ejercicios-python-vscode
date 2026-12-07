class Vehiculo:
    soy_publico = "Hola, soy un atributo público"
    __soy_privado = "Hola, soy un atributo privado"

    def __init__(self, color, marca, modelo, velocidad, caballaje, plazas):
        self.color = color
        self.marca = marca
        self.modelo = modelo
        self.velocidad = velocidad
        self.caballaje = caballaje
        self.plazas = plazas

    def getPrivado(self):
        return self.__soy_privado

    def getColor(self):
        return self.color

    def getMarca(self):
        return self.marca

    def getModelo(self):
        return self.modelo

    def getVelocidad(self):
        return self.velocidad

    def getInfo(self):
        info = "--- Información del vehículo ---"
        info += "\nColor: " + self.getColor()
        info += "\nMarca: " + self.getMarca()
        info += "\nModelo: " + self.getModelo()
        info += "\nVelocidad: " + str(self.getVelocidad())
        return info
