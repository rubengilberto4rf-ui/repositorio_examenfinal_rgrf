"""
Programa que convierte precios , y en caso haya errores deben ser indicados (ValueError),
 debe mostar las listas con los precios corregidos y promedio de los tres valores ingresados
"""
# Definiendo la funcion para convertir precio (excepciones ValueError)
def convertir_precio(texto: str) -> float:
    if not texto.strip():
        raise ValueError("El precio no puede estar vacío")

    try:
        valor_ingresado = float(texto)
    except ValueError:
        raise ValueError("Formato de precio inválido")

    if valor_ingresado < 0:
        raise ValueError("El precio no puede ser negativo")

    return valor_ingresado

# >>>>>>>>>>>>>>>>>>>>>>> Programa de coonversion <<<<<<<<<<<<<<<<<<<<<<<<<<<
precios = []

for i in range(3):
    while True:
        entrada = input(f"Ingrese el precio {i+1}: ")
        try:
            precio = convertir_precio(entrada)
            precios.append(precio)
            break
        except ValueError as e:
            print(f"Error: {e}. Ingrese correctamente el precio.")

# Imprimiendo resultados de conversion
print("\nLista de precios convertidos:", precios)
promedio = sum(precios) / len(precios)
print(f"El precio promedio de los tres valores ingresados es: {promedio:.2f}")

