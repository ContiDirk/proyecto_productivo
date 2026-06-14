minutos: int
dia: str
turno: str
costo_llamada: float
impuesto: float
total_pagar: float

# Ejercicio Condicional 7: Pago de llamada telefónica

minutos = int(input("Ingrese la duración de la llamada en minutos: "))
dia = input("Ingrese el día de la llamada: ").lower()
turno = input("Ingrese el turno de la llamada (diurno/nocturno): ").lower()

if minutos <= 5:
    costo_llamada = minutos * 1.00
elif minutos <= 8:
    costo_llamada = 5 * 1.00 + (minutos - 5) * 0.80
elif minutos <= 10:
    costo_llamada = 5 * 1.00 + 3 * 0.80 + (minutos - 8) * 0.70
else:
    costo_llamada = 5 * 1.00 + 3 * 0.80 + 2 * 0.70 + (minutos - 10) * 0.50

if dia == "domingo" and turno == "nocturno":
    impuesto = costo_llamada * 0.05
elif dia == "domingo":
    impuesto = costo_llamada * 0.03
else:
    impuesto = 0

total_pagar = costo_llamada + impuesto

print("Costo de la llamada: S/", round(costo_llamada, 2))
print("Impuesto aplicado: S/", round(impuesto, 2))
print("Total a pagar: S/", round(total_pagar, 2))
