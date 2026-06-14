
monto: int
cantidad: int
restante: int
denominaciones: list[int]
denominacion: int

# Ejercicio Secuencial 2: Cajero automático por denominaciones

monto = int(input("Ingrese el monto a retirar: "))

denominaciones = [200, 100, 50, 20, 10, 5, 1]

print("\nDistribución del dinero:")

for denominacion in denominaciones:
    cantidad = monto // denominacion
    monto = monto % denominacion
    print(f"S/ {denominacion}: {cantidad}")