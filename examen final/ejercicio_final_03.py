"""
Progarma que es un decorador de conteo
Ejecuta lo siguiente:
-El decorador retornará la cantidad de parámetros que hayas usado en la
función y que a su vez evaluará que deba ser mayor que 1 para procesar esta
lógica, caso contrario indicarlo con un mensaje respectivamente al usuario.
- Al final de la función decorada indicará mediante un mensaje que la función
fue ejecutada exitosamente.
- La función que vas a crear va a capturar, la edad, nombre de un alumno, la
hora y el minuto en que fue registrado (usar la librería correspondiente de
tiempo)
Mostrando un mensaje siguiente: “Pedro de 30 años ha sido registrado a las
16 horas con 20 minutos”
- La función que será decorada también estará pasando 4 notas que calculará
la media del estudiante

"""

from datetime import datetime

#Definiendo el Decorador de conteo

def contador_parametros(func):
    def wrapper(*args, **kwargs):
        total_parametros = len(args) + len(kwargs)

        if total_parametros <= 1:
            print(f"La función requiere más de 1 parámetro para ejecutarse. Se recibieron {total_parametros}.")
            return

        print(f"La función recibió {total_parametros} parámetros. Procesando...")

        resultado = func(*args, **kwargs)

        print("La función fue ejecutada exitosamente.")
        return resultado

    return wrapper

# Efectuando la funcion decorada
@contador_parametros
def registrar_alumno(nombre, edad, nota1, nota2, nota3, nota4):
    ahora = datetime.now()
    hora = ahora.hour
    minuto = ahora.minute

    promedio = (nota1 + nota2 + nota3 + nota4) / 4

    print(f"{nombre} de {edad} años ha sido registrado a las {hora} horas con {minuto} minutos.")
    print(f"Su promedio es: {promedio:.2f}")

# >>>>>>>> Ejecutando la prueba <<<<<<<<<<<<
registrar_alumno("Pedro", 30, 17, 18, 15, 14)




