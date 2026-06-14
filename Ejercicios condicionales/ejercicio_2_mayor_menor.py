numero1: int
numero2: int
numero3: int
mayor: int
menor: int

# Ejercicio Condicional 2: Mayor y menor de tres números

numero1 = int(input("Ingrese el primer número: "))
numero2 = int(input("Ingrese el segundo número: "))
numero3 = int(input("Ingrese el tercer número: "))

mayor = numero1
menor = numero1

if numero2 > mayor:
    mayor = numero2

if numero3 > mayor:
    mayor = numero3

if numero2 < menor:
    menor = numero2

if numero3 < menor:
    menor = numero3

print("El número mayor es:", mayor)
print("El número menor es:", menor)
