n: int
suma_pares: int
suma_impares: int
cont_pares: int
cont_impares: int
i: int
promedio_pares: float
promedio_impares: float

# Ejercicio Repetitivo 1: Suma y promedio de pares e impares

n = int(input("Ingrese el valor de N: "))

suma_pares = 0
suma_impares = 0
cont_pares = 0
cont_impares = 0

for i in range(1, n + 1):
    if i % 2 == 0:
        suma_pares += i
        cont_pares += 1
    else:
        suma_impares += i
        cont_impares += 1

promedio_pares = suma_pares / cont_pares if cont_pares > 0 else 0
promedio_impares = suma_impares / cont_impares if cont_impares > 0 else 0

print("\nResultados:")
print("Suma de pares:", suma_pares)
print("Promedio de pares:", round(promedio_pares, 2))
print("Suma de impares:", suma_impares)
print("Promedio de impares:", round(promedio_impares, 2))
