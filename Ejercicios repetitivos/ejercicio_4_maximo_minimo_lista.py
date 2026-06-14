n: int
numero: int
maximo: int
minimo: int
i: int

# Ejercicio Repetitivo 4: Máximo y mínimo de una lista de números

n = int(input("Ingrese la cantidad de números: "))

numero = int(input("Ingrese el número 1: "))
maximo = numero
minimo = numero

for i in range(2, n + 1):
    numero = int(input(f"Ingrese el número {i}: "))

    if numero > maximo:
        maximo = numero

    if numero < minimo:
        minimo = numero

print("\nResultados:")
print("El número máximo es:", maximo)
print("El número mínimo es:", minimo)
