sueldo_base: float
venta1: float
venta2: float
venta3: float
total_ventas: float
comision: float
total_recibir: float

# Ejercicio Secuencial 4: Sueldo de vendedor con comisión

sueldo_base = float(input("Ingrese el sueldo base del vendedor: "))
venta1 = float(input("Ingrese el monto de la primera venta: "))
venta2 = float(input("Ingrese el monto de la segunda venta: "))
venta3 = float(input("Ingrese el monto de la tercera venta: "))

total_ventas = venta1 + venta2 + venta3
comision = total_ventas * 0.25
total_recibir = sueldo_base + comision

print("El total de ventas es: S/", round(total_ventas, 2))
print("La comisión del vendedor es: S/", round(comision, 2))
print("El total que recibirá en el mes es: S/", round(total_recibir, 2))
