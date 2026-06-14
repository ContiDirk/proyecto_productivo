n: int
x: int
numero: int
menores: int
mayores: int
iguales: int
entre_1_y_x: int
ninguna: int
i: int
porcentaje_menores: float
porcentaje_mayores: float
porcentaje_iguales: float
porcentaje_entre_1_y_x: float
porcentaje_ninguna: float

# Ejercicio Repetitivo 3: Porcentajes respecto a X

n = int(input("Ingrese la cantidad de números: "))
x = int(input("Ingrese el valor de X: "))

menores = 0
mayores = 0
iguales = 0
entre_1_y_x = 0
ninguna = 0

for i in range(1, n + 1):
    numero = int(input(f"Ingrese el número {i}: "))

    if numero < x:
        menores += 1
    elif numero > x:
        mayores += 1
    else:
        iguales += 1

    if 1 <= numero <= x:
        entre_1_y_x += 1
    elif numero != x and numero > x:
        ninguna += 1
    elif numero < 1:
        ninguna += 1

porcentaje_menores = menores * 100 / n
porcentaje_mayores = mayores * 100 / n
porcentaje_iguales = iguales * 100 / n
porcentaje_entre_1_y_x = entre_1_y_x * 100 / n
porcentaje_ninguna = ninguna * 100 / n

print("\nResultados:")
print("Porcentaje de números menores que X:", round(porcentaje_menores, 2), "%")
print("Porcentaje de números mayores que X:", round(porcentaje_mayores, 2), "%")
print("Porcentaje de números iguales a X:", round(porcentaje_iguales, 2), "%")
print("Porcentaje de números comprendidos entre 1 y X:", round(porcentaje_entre_1_y_x, 2), "%")
print("Porcentaje de números que no cumplen ninguna condición:", round(porcentaje_ninguna, 2), "%")
