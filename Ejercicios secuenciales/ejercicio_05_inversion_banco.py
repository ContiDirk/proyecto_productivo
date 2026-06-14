capital: float
interes_mensual: float
meses: int
ganancia: float
monto_final: float

# Ejercicio Secuencial 5: Ganancia por inversión bancaria

capital = float(input("Ingrese el capital a invertir: "))

interes_mensual = 0.02
meses = 12

ganancia = capital * interes_mensual * meses
monto_final = capital + ganancia

print("La ganancia después de un año es: S/", round(ganancia, 2))
print("El monto final después de un año es: S/", round(monto_final, 2))
