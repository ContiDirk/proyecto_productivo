
inversion1: float
inversion2: float
inversion3: float
total_inversion: float
porcentaje1: float
porcentaje2: float
porcentaje3: float

# Ejercicio Secuencial 3: Porcentaje de inversión de tres personas

inversion1 = float(input("Ingrese la inversión de la primera persona: "))
inversion2 = float(input("Ingrese la inversión de la segunda persona: "))
inversion3 = float(input("Ingrese la inversión de la tercera persona: "))

total_inversion = inversion1 + inversion2 + inversion3

porcentaje1 = (inversion1 / total_inversion) * 100
porcentaje2 = (inversion2 / total_inversion) * 100
porcentaje3 = (inversion3 / total_inversion) * 100

print("El total invertido es: S/", round(total_inversion, 2))
print("Porcentaje de la primera persona:", round(porcentaje1, 2), "%")
print("Porcentaje de la segunda persona:", round(porcentaje2, 2), "%")
print("Porcentaje de la tercera persona:", round(porcentaje3, 2), "%")