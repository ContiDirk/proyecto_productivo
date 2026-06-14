edad: int
ingreso: float
tributo: float

# Ejercicio Condicional 3: Determinar si debe tributar

edad = int(input("Ingrese su edad: "))
ingreso = float(input("Ingrese su ingreso mensual: "))

if edad > 18 and ingreso >= 3000:
    tributo = ingreso * 0.05
    print("Debe tributar.")
    print("Monto a tributar: S/", round(tributo, 2))
else:
    print("No debe tributar.")
