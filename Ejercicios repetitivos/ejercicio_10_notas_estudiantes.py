n: int
notas: list[int]
mayor: int
menor: int
aprobados: int
desaprobados: int
pares: int
impares: int
promedio: float
nota: int
cantidad_mayor: int
cantidad_menor: int
porcentaje_aprobados: float
porcentaje_desaprobados: float

# Ejercicio Repetitivo 10: Notas de estudiantes

while True:
    n = int(input("Ingrese la cantidad de estudiantes entre 5 y 20: "))
    if 5 <= n <= 20:
        break
    else:
        print("Error: la cantidad debe estar entre 5 y 20.")

notas = []

for i in range(1, n + 1):
    while True:
        nota = int(input(f"Ingrese la nota del estudiante {i}: "))
        if 0 <= nota <= 20:
            notas.append(nota)
            break
        else:
            print("Error: la nota debe estar entre 0 y 20.")

mayor = max(notas)
menor = min(notas)
promedio = sum(notas) / n

cantidad_mayor = notas.count(mayor)
cantidad_menor = notas.count(menor)

pares = 0
impares = 0
aprobados = 0
desaprobados = 0

for nota in notas:
    if nota % 2 == 0:
        pares += 1
    else:
        impares += 1

    if nota >= 13:
        aprobados += 1
    else:
        desaprobados += 1

porcentaje_aprobados = aprobados * 100 / n
porcentaje_desaprobados = desaprobados * 100 / n

print("\nResultados del salón:")
print("Mayor nota:", mayor)
print("Menor nota:", menor)
print("Cantidad de alumnos con mayor nota:", cantidad_mayor)
print("Cantidad de alumnos con menor nota:", cantidad_menor)
print("Promedio del salón:", round(promedio, 2))
print("Cantidad de notas pares:", pares)
print("Cantidad de notas impares:", impares)
print("Alumnos aprobados:", aprobados)
print("Alumnos desaprobados:", desaprobados)
print("Porcentaje de aprobados:", round(porcentaje_aprobados, 2), "%")
print("Porcentaje de desaprobados:", round(porcentaje_desaprobados, 2), "%")
