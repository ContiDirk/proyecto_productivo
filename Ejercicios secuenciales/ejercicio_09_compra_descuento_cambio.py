monto_base: float
porcentaje_descuento: float
dinero_pagado: float
descuento: float
total_pagar: float
cambio: float

# Ejercicio Secuencial 9: Compra con descuento y cambio

monto_base = float(input("Ingrese el monto base de la compra: "))
porcentaje_descuento = float(input("Ingrese el porcentaje de descuento: "))
dinero_pagado = float(input("Ingrese el dinero entregado por el cliente: "))

descuento = monto_base * (porcentaje_descuento / 100)
total_pagar = monto_base - descuento
cambio = dinero_pagado - total_pagar

print("El descuento aplicado es: S/", round(descuento, 2))
print("El total a pagar es: S/", round(total_pagar, 2))
print("El cambio que recibirá el cliente es: S/", round(cambio, 2))
