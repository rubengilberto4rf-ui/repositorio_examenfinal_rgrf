"""
Clase base Persona
o Atributos: nombre, edad, nacionalidad="peruana", saldo=0.0.
o Métodos para esta clase:
▪ actualizar_nombre(nombre) y actualizar_edad(edad)
(validar edad > 0).
▪ cumplir_anios() (incrementa edad en 1).
▪ mostrar_saldo() (imprime el saldo actual).
▪ transferir(destino, monto) (si no hay fondos
suficientes, imprimir “Saldo insuficiente”; si hay,
basarse en self y acreditar a destino).
"""

#Clase principal
class Persona:
    def __init__(self, nombre, edad, nacionalidad="peruana", saldo=0.0):
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad
        self.saldo = saldo

    def actualizar_nombre(self, nombre):
        self.nombre = nombre

    def actualizar_edad(self, edad):
        if edad > 0:
            self.edad = edad
        else:
            print("La edad debe ser mayor a 0")

    def cumplir_anios(self):
        self.edad += 1

    def mostrar_saldo(self):
        print(f"Saldo actual de {self.nombre}: {self.saldo:.2f}")

    def transferir(self, destino, monto):
        if self.saldo < monto:
            print(f"{self.nombre}: Saldo insuficiente para transferir {monto}")
        else:
            self.saldo -= monto
            destino.saldo += monto
            print(f"Transferencia de {monto} realizada de {self.nombre} a {destino.nombre}")

#Clase heredera de Persona
class Empleado(Persona):
        def __init__(self, nombre, edad, sueldo, nacionalidad="peruana", saldo=0.0):
            super().__init__(nombre, edad, nacionalidad, saldo)
            self.sueldo = sueldo

        def aumento_sueldo(self, porcentaje=0.30):
            self.sueldo += self.sueldo * porcentaje

        def prediccion(self, anio_objetivo, edad_param=None):
            if edad_param is not None and edad_param < self.edad:
                print("No es posible realizar la operación")
                return
            edad_futura = edad_param if edad_param is not None else self.edad
            print(f"En el año {anio_objetivo} tendrá {edad_futura} años")

# Probando ejecucion de clases

print(">>>>>>>>>>>>> Creando Empleados <<<<<<<<<<<<<<<<<<<<<<<<")
empleado1 = Empleado("Ruben", 30, sueldo=2350, saldo=500)
empleado2 = Empleado("Raul", 28, sueldo=2200, saldo=430)

print("\n=== Aplicar incremento de sueldo 2 veces ===")
empleado1.aumento_sueldo()
empleado1.aumento_sueldo()
print(f"Sueldo de {empleado1.nombre}: {empleado1.sueldo:.2f}")

print("\n>>>>>>>>>>> Transferencia entre empleados <<<<<<<<<<<<<<<<")
empleado1.mostrar_saldo()
empleado2.mostrar_saldo()
empleado1.transferir(empleado2, 200)
empleado1.mostrar_saldo()
empleado2.mostrar_saldo()

print("\n<<<<<<< Probar saldo insuficiente >>>>>>>>>")
empleado2.transferir(empleado1, 1000)

print("\n<<<<<<<<<<< Probar predicción (caso invalido y valido) >>>>>>>>>>>")
empleado1.prediccion(2030)
empleado1.prediccion(2030, edad_param=20)
empleado1.prediccion(2030, edad_param=40)



