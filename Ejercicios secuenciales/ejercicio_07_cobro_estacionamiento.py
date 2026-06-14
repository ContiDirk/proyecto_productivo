horas: int
minutos: int
pago_horas: float
pago_minutos: float
total_pagar: float

# Ejercicio Secuencial 7: Cobro de estacionamiento

horas = int(input("Ingrese la cantidad de horas usadas: "))
minutos = int(input("Ingrese la cantidad de minutos adicionales: "))

pago_horas = horas * 5.00
pago_minutos = minutos * 0.10
total_pagar = pago_horas + pago_minutos

print("Pago por horas: S/", round(pago_horas, 2))
print("Pago por minutos adicionales: S/", round(pago_minutos, 2))
print("Total a pagar: S/", round(total_pagar, 2))
