"""
Crear un programa usando decoradores para mostrar solo la hora
y el minuto del momento que se usa el decorador
Reglas:
- Al ejecutar el decorador mostrará un mensaje: “El decorador está siendo
ejecutado a las H con m minutos y S segundos”
- Crear la función decorador adecuadamente que sumará los elementos de la
función que pasará como parámetro de la función decoradora
- Crear una función, por ejemplo: usando 6 números e indicar el mayor de
todos ellos (o x números) para decorarla con la función anterior.
- Usar la propiedad de N parámetros para la función a decorar usando sus key
y values (**kwards) para usar más de 6 valores en la función (value_7 = 10,
value_8 = 22, value_9=45) y visualizar los resultados usando el decorador
implementado con un mínimo tres ejemplos.
"""

from datetime import datetime

# Definiendo el Decorador
def decorador_tiempo_y_suma(func):
    def wrapper(*args, **kwargs):
        ahora = datetime.now()
        print(f"El decorador está siendo ejecutado a las {ahora.hour} horas con {ahora.minute} minutos y {ahora.second} segundos")

        # Ejecucion de funcion principal del tiempo y suma de valores
        resultado = func(*args, **kwargs)

        total = sum(args) + sum(kwargs.values())
        print(f"Suma total de los valores: {total}")

        return resultado
    return wrapper

# Ejecucion de la funcion decorada
@decorador_tiempo_y_suma
def mayor_valor(**kwargs):
        if not kwargs:
            print("No se recibieron valores.")
            return
        mayor = max(kwargs.values())
        print(f"El mayor valor es: {mayor}")

# Para 3 casos

print(">>>>>>>> Caso_1 <<<<<<<<<<")
mayor_valor(a=11, b=25, c=35, d=56, e=51, f=80)

print("\n>>>>>>>>>>> Caso_2 <<<<<<<<<<<<<")
mayor_valor(numero_1=450, numero_2=690, numero_3=120, numero_4=87)

print("\n>>>>>>>>>>>>>>> Caso 3 <<<<<<<<<<<<<<<<<<<<")
mayor_valor(value_1=13, value_2=17, value_3=23, value_4=33, value_5=15, value_6=9, value_7=10, value_8=22, value_9=45)


