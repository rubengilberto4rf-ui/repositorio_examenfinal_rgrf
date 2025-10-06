"""
Programa que toma en cuenta una lista de string de nombres , quita espacios,
convierte en tipo titulo, devuelve nombres sin duplicados , y mantiene la lista original
"""
# Definiendo la funcion para normalizar nombres de la lista

def normalizar_nombres(nombres):
    nombres_normalizados = []
    procesados = set()

    for item in nombres:
        # Quitar espacios extremos
        limpio = item.strip()
        # Separar si hay varios nombres en un solo string
        for nombre in limpio.split():
            nombre_titulo = nombre.title()
            if nombre_titulo not in procesados:
                nombres_normalizados.append(nombre_titulo)
                procesados.add(nombre_titulo)

    return nombres_normalizados

# >>>>>>>>>>>>>>>>>>>>>>> Programa para normalizar nombres <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<
# Lista original (nombres con espacios y algunos repetidos)
lista_nombres = ["  ruben     ", "javier    ", "     raul", "Janet", "     Esther","raul      "]

print("Lista original:", lista_nombres)
resultado = normalizar_nombres(lista_nombres)
print("Lista normalizada:", resultado)

