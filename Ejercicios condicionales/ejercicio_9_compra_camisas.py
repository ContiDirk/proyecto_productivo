cantidad: int
precio_unitario: float
total_sin_descuento: float
porcentaje_descuento: float
monto_descuento: float
total_con_descuento: float

# Ejercicio Condicional 9: Compra de camisas con descuento

cantidad = int(input("Ingrese la cantidad de camisas compradas: "))
precio_unitario = float(input("Ingrese el precio unitario de cada camisa: "))

total_sin_descuento = cantidad * precio_unitario

if cantidad >= 1 and cantidad <= 4:
    porcentaje_descuento = 12.5
elif cantidad >= 5 and cantidad <= 8:
    porcentaje_descuento = 20
elif cantidad > 8:
    porcentaje_descuento = 31.5
else:
    porcentaje_descuento = 0

monto_descuento = total_sin_descuento * (porcentaje_descuento / 100)
total_con_descuento = total_sin_descuento - monto_descuento

print("Compra final sin descuento: S/", round(total_sin_descuento, 2))
print("Porcentaje de descuento:", porcentaje_descuento, "%")
print("Monto del descuento: S/", round(monto_descuento, 2))
print("Compra final con descuento: S/", round(total_con_descuento, 2))
