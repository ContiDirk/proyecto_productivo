cantidad: int
precio_unitario: int
total: int

# Ejercicio Condicional 1: Pago en una llantera

cantidad = int(input("Ingrese la cantidad de llantas compradas: "))

if cantidad < 5:
    precio_unitario = 150
else:
    precio_unitario = 120

total = cantidad * precio_unitario

print("Precio unitario: S/", precio_unitario)
print("Total a pagar: S/", total)
