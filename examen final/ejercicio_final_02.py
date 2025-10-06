"""
Utilizar el concepto de módulo necesariamente.
Programa que utiliza el modulo (lista_ejercicio_02)
Probando para dos caso minimos
"""

import lista_ejercicio_02 as lu

print(">>>>>> CASO_1 <<<<<<<")
lista1 = lu.generar_lista_aleatoria(8)
no_repetidos1 = lu.obtener_no_repetidos(lista1)
lu.ordenar_listas(no_repetidos1)
lu.mayor_par(no_repetidos1)

print("\n>>>>>>>>> CASO_2 <<<<<<<<<")
lista2 = lu.generar_lista_aleatoria(5)
no_repetidos2 = lu.obtener_no_repetidos(lista2)
lu.ordenar_listas(no_repetidos2)
lu.mayor_par(no_repetidos2)

