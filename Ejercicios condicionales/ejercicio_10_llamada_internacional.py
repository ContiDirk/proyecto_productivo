codigo: int
minutos: int
zona: str
costo_minuto: float
costo_total: float

# Ejercicio Condicional 10: Llamada telefónica internacional

codigo = int(input("Ingrese el código de la zona geográfica: "))
minutos = int(input("Ingrese la cantidad de minutos hablados: "))

if codigo == 10:
    zona = "América del norte"
    costo_minuto = 2.2
elif codigo == 12:
    zona = "América del centro"
    costo_minuto = 2.5
elif codigo == 20:
    zona = "América del sur"
    costo_minuto = 1.2
elif codigo == 22:
    zona = "Asia"
    costo_minuto = 3.5
elif codigo == 30:
    zona = "Europa"
    costo_minuto = 3.0
elif codigo == 32:
    zona = "África"
    costo_minuto = 3.2
else:
    zona = "Código no válido"
    costo_minuto = 0

if costo_minuto > 0:
    costo_total = minutos * costo_minuto

    print("Zona geográfica:", zona)
    print("Costo por minuto: S/", costo_minuto)
    print("Costo total de la llamada: S/", round(costo_total, 2))
else:
    print("El código ingresado no existe.")
