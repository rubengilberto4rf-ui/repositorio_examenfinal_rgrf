"""
Programa que calcula el promedio de cada estudiante, indicando si esta aprobado o no
 asi como obtener el promedio de todos
"""
# Definiendo la funcion para procesar las notas

def procesar_notas(estudiantes):
    consolidado = {}
    for nombre, notas in estudiantes.items():
        promedio = sum(notas) / len(notas)
        estado = "aprobado" if promedio >= 11 else "desaprobado"
        consolidado[nombre] = {"promedio": promedio, "estado": estado}

    return consolidado

# >>>>>>>>>>>>>>>>>>>Programa que procesa notas <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<
estudiantes = {
    "Ruben Rodriguez": [11, 11, 14],
    "Javier Quintanilla": [15, 11, 12],
    "Janeth Solis": [14, 16, 18],
    "Raul Romero": [17, 17, 13]
}

resultado_final = procesar_notas(estudiantes)

# Imprimiendo resultados de cada alumno y si estan aprobados o no
for estudiante, datos in resultado_final.items():
    print(f"{estudiante}: Promedio = {datos['promedio']:.2f}, Estado = {datos['estado']}")

# Mostrar al estudiante con mayor promedio de todos
mejor_estudiante = max(resultado_final, key=lambda x: resultado_final[x]["promedio"])
print(f"\nEl estudiante con mayor promedio de todos es {mejor_estudiante} con {resultado_final[mejor_estudiante]['promedio']:.2f}")

