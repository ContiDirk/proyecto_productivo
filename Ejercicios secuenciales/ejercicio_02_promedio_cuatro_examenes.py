
nota1: float
nota2: float
nota3: float
nota4: float
promedio: float

# Ejercicio Secuencial 1: Promedio de cuatro exámenes

nota1 = float(input("Ingrese la nota 1: "))
nota2 = float(input("Ingrese la nota 2: "))
nota3 = float(input("Ingrese la nota 3: "))
nota4 = float(input("Ingrese la nota 4: "))

promedio = (nota1 + nota2 + nota3 + nota4) / 4

print("El promedio del estudiante es:", round(promedio, 2))