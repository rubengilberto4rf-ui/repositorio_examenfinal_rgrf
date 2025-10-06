"""
Caso: Reporte de calificaciones:
"""
# Calificaciones obtenidas (pesos: matematicas: 40%, ciencia: 30% e historia: 30%)
matematica = 17
ciencia = 14
historia = 15
# Nota final ponderada del alumno
nota_f = 0.4 * matematica + 0.3 * ciencia + 0.3 * historia
print(f"La nota final es: {nota_f:.1f}")

# Condicional si aprueba el alumno (para nota >= 13.0)
aprobar = nota_f >= 13.0
print(f"¿Aprobado?: {aprobar}")
aprobado_f = "Aprobado" if aprobar else "Desaprobado"
print (f"El estudiante obtuvo una nota final de {nota_f:.1f} y su estado final es {aprobado_f}")
