# 1. Importar módulo propio
import mimodulo
from mimodulo import holaMundo

print(mimodulo.holaMundo("Carlos Saxo"))
print(holaMundo("Carlos Saxo"))

# 2. Módulo de fechas (datetime)
import datetime
print("Fecha hoy:", datetime.date.today())

fecha_completa = datetime.datetime.now()
print("Fecha completa:", fecha_completa)
print("Año:", fecha_completa.year)

fecha_personalizada = fecha_completa.strftime("%d/%m/%Y, %H:%M:%S")
print("Fecha personalizada:", fecha_personalizada)

# 3. Módulo de matemáticas (math)
import math
print("Raíz cuadrada de 10:", math.sqrt(10))
print("Número pi:", math.pi)
print("Redondear al alza (6.8):", math.ceil(6.8))
print("Redondear a la baja (6.8):", math.floor(6.8))

# 4. Módulo aleatorio (random)
import random
print("Número aleatorio entre 15 y 67:", random.randint(15, 67))
