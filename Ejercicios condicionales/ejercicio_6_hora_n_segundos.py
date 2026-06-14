hora: int
minuto: int
segundo: int
n_segundos: int
total_segundos: int
nueva_hora: int
nuevo_minuto: int
nuevo_segundo: int

# Ejercicio Condicional 6: Hora N segundos después

hora = int(input("Ingrese la hora: "))
minuto = int(input("Ingrese los minutos: "))
segundo = int(input("Ingrese los segundos: "))
n_segundos = int(input("Ingrese la cantidad de segundos a sumar: "))

total_segundos = hora * 3600 + minuto * 60 + segundo
total_segundos = total_segundos + n_segundos

total_segundos = total_segundos % 86400

nueva_hora = total_segundos // 3600
total_segundos = total_segundos % 3600

nuevo_minuto = total_segundos // 60
nuevo_segundo = total_segundos % 60

print("La nueva hora es:")
print(f"{nueva_hora:02d}:{nuevo_minuto:02d}:{nuevo_segundo:02d}")
