"""
Caso: Calculadora de propina
"""
# Informacion sobre cuenta realizada en el restaurante
cuenta_1 = float (input("Ingresar el total de la cuenta: "))
porcentaje_prop = float(input("Ingresar el porcentaje de la propina (en %): "))
numero_benef = int(input("Ingresar el numero de personas que dividiran la cuenta: "))

#Determinacion de total de propina y pago a cada persona
monto_total = (cuenta_1 * porcentaje_prop / 100) + cuenta_1
total_cada_benef = monto_total / numero_benef

print(f"\nMonto total con propina: S/. {monto_total:.2f}")
print(f"Cada persona debe pagar: S/. {total_cada_benef:.2f}")
# Advertencia si el monto por persona supera los 100
if total_cada_benef > 100:
    print("¡Advertencia! El monto por persona supera los S/. 100")

