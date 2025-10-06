"""
Funciones para ejercicio_final_02.py
Realiza lo siguiente:
Crear una función que le permitirá almacenar X números aleatorios en
una lista y finalmente los imprimirá por consola al llamar la función. X
solo puede ser entero. No otro tipo de dato. Y también un índice
existente en la lista (usar para esto excepciones)
- Crear una función que le permita almacenar los números no repetidos de
la lista anterior, la función retornará este valor para que pueda ser
impreso por consola.
- Crear una función donde se creará una lista para ordenar de mayor a
menor la lista que se creó en el ítem anterior (número no repetidos) y
otra lista para ordenarlas de menor a mayor, retornar este valor e
imprimirlos por consola.
- Crear una función para indicar cuál es el mayor número par de la lista
(lista de la regla 2), retornar este valor e imprimirlo por consola.
"""
import random

def generar_lista_aleatoria(x):
    try:
        if not isinstance(x, int):
            raise ValueError("El valor X debe ser un número entero.")
        lista = [random.randint(1, 100) for _ in range(x)]
        print(f"Lista generada ({x} elementos): {lista}")

        indice = int(input("Ingrese un índice para ver el valor correspondiente: "))
        try:
            print(f"Valor en el índice {indice}: {lista[indice]}")
        except IndexError:
            print("Error: El índice ingresado está fuera del rango de la lista.")
        return lista

    except ValueError as e:
        print(f"Error: {e}")
        return []

def obtener_no_repetidos(lista):
    no_repetidos = list(set(lista))
    print(f"Números no repetidos: {no_repetidos}")
    return no_repetidos

def ordenar_listas(lista):
    mayor_a_menor = sorted(lista, reverse=True)
    menor_a_mayor = sorted(lista)
    print(f"Orden mayor a menor: {mayor_a_menor}")
    print(f"Orden menor a mayor: {menor_a_mayor}")
    return mayor_a_menor, menor_a_mayor

def mayor_par(lista):
    pares = [num for num in lista if num % 2 == 0]
    if pares:
        mayor = max(pares)
        print(f"Mayor número par: {mayor}")
        return mayor
    else:
        print("No hay números pares en la lista.")
        return None

