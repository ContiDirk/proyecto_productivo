numero1: int
numero2: int
factorial1: int
factorial2: int
i: int
menor_numero: int

# Ejercicio Repetitivo 7: Factorial de dos números y comparación

numero1 = int(input("Ingrese el primer número: "))
numero2 = int(input("Ingrese el segundo número: "))

factorial1 = 1
factorial2 = 1

print(f"\n{numero1}! >", end=" ")
for i in range(1, numero1 + 1):
    factorial1 *= i
    if i < numero1:
        print(i, end="x")
    else:
        print(i)

print(f"{numero2}! >", end=" ")
for i in range(1, numero2 + 1):
    factorial2 *= i
    if i < numero2:
        print(i, end="x")
    else:
        print(i)

menor_numero = numero1 if numero1 < numero2 else numero2

print("\nResultados:")
print(f"{numero1}! =", factorial1)
print(f"{numero2}! =", factorial2)
print("Son iguales hasta el múltiplo", menor_numero)
