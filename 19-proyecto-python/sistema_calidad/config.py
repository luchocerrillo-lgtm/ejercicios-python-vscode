"""Configuración general del sistema de calidad (valores de los apuntes)."""
import os

MODALIDADES = ("Presencial", "Virtual", "A Distancia")

DURACION_REGISTRO_ANIOS = 7          # Duración registro calificado: 7 años
DIAS_PRIMERA_AUTOEVALUACION = 367    # 1ª autoevaluación: 367 días después del inicio
ANIOS_SEGUNDA_AUTOEVALUACION = 2.5   # 2ª autoevaluación: 2,5 años
ANIOS_TERCERA_AUTOEVALUACION = 5     # 3ª autoevaluación: 5 años

CALIFICACION_MIN, CALIFICACION_MAX = 1, 5

# Carpeta donde se copian las evidencias reales (si el archivo existe)
RUTA_EVIDENCIAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "evidencias")
