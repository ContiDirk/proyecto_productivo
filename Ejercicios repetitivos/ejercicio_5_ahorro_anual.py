deposito: float
ahorro_total: float
mes: int

# Ejercicio Repetitivo 5: Ahorro anual con depósitos mensuales

ahorro_total = 0

for mes in range(1, 13):
    deposito = float(input(f"Ingrese el depósito del mes {mes}: "))
    ahorro_total += deposito

    print("Ahorro acumulado hasta el mes", mes, ": S/", round(ahorro_total, 2))

print("\nResultado final:")
print("El ahorro total después de 12 meses es: S/", round(ahorro_total, 2))
