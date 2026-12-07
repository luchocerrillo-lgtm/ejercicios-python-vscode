class Persona:
    def getNombre(self):
        return self.nombre

    def getApellidos(self):
        return self.apellidos

    def setNombre(self, nombre):
        self.nombre = nombre

    def setApellidos(self, apellidos):
        self.apellidos = apellidos

    def hablar(self):
        return "Estoy hablando"

    def caminar(self):
        return "Estoy caminando"


class Informatico(Persona):
    def __init__(self):
        self.lenguajes = "HTML, CSS, JavaScript, PHP"
        self.experiencia = 5

    def getLenguajes(self):
        return self.lenguajes

    def programar(self):
        return "Estoy programando"


class TecnicoRedes(Informatico):
    def __init__(self):
        super().__init__()
        self.auditarRedes = 'experto'
        self.experienciaRedes = 15

    def auditoria(self):
        return "Estoy auditando una red"
