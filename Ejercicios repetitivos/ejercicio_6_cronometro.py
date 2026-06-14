import time

horas: int
minutos: int
segundos: int
limite_horas: int
limite_minutos: int
limite_segundos: int
total_segundos: int
contador: int

# Ejercicio Repetitivo 6: Cronómetro referencial

limite_horas = int(input("Ingrese la cantidad de horas: "))
limite_minutos = int(input("Ingrese la cantidad de minutos: "))
limite_segundos = int(input("Ingrese la cantidad de segundos: "))

total_segundos = limite_horas * 3600 + limite_minutos * 60 + limite_segundos

for contador in range(0, total_segundos + 1):
    horas = contador // 3600
    minutos = (contador % 3600) // 60
    segundos = contador % 60

    print(f"{horas:02d}:{minutos:02d}:{segundos:02d}")
    time.sleep(1)

print("Cronómetro finalizado.")
