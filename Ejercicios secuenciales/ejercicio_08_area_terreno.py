lado1: float
lado2: float
lado3: float
semiperimetro: float
area: float

# Ejercicio Secuencial 8: Área de un terreno con tres lados

lado1 = float(input("Ingrese el primer lado del terreno: "))
lado2 = float(input("Ingrese el segundo lado del terreno: "))
lado3 = float(input("Ingrese el tercer lado del terreno: "))

semiperimetro = (lado1 + lado2 + lado3) / 2

area = (
    semiperimetro
    * (semiperimetro - lado1)
    * (semiperimetro - lado2)
    * (semiperimetro - lado3)
) ** 0.5

print("El área del terreno es:", round(area, 2), "m²")
