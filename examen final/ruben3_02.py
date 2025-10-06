"""
Usando los tipos de datos y sus conversiones
"""
# Ingresando la informacion: nombre, salario, edad y compañia
nombre = "ruben"
salario = 2500
edad = "59"
compania = "UNAC"
# Identificando tipo de variables
print ("variable nombre es:", type(nombre))
print ("variable salario es:", type(salario))
print ("variable edad es:", type(edad))
print ("variable compania es:", type(compania))
# Identificando si la edad es mayor a 30 para usar condicional
edad_1 = int(edad)
if edad_1 > 30:
    mensaje = "Usted tiene un bono de 10% en el mes de diciembre"
    bono_adic = 0.10
else:
    mensaje = "Usted tiene un bono de 5% en el mes de diciembre"
    bono_adic = 0.05
print (mensaje)
# Bono Final a determinar
bono_final = salario ** 2 + bono_adic * salario
print (bono_final)

