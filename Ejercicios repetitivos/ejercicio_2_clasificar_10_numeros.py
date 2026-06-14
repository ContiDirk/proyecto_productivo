numero: int
pares: int
impares: int
positivos: int
neutros: int
negativos: int
i: int

# Ejercicio Repetitivo 2: Clasificar 10 números

pares = 0
impares = 0
positivos = 0
neutros = 0
negativos = 0

for i in range(1, 11):
    numero = int(input(f"Ingrese el número {i}: "))

    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

    if numero > 0:
        positivos += 1
    elif numero < 0:
        negativos += 1
    else:
        neutros += 1

print("\nResultados:")
print("Cantidad de números pares:", pares)
print("Cantidad de números impares:", impares)
print("Cantidad de números positivos:", positivos)
print("Cantidad de números neutros:", neutros)
print("Cantidad de números negativos:", negativos)
