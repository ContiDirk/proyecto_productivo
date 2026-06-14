
velocidad_inicial_kmh: float
velocidad_inicial_ms: float
aceleracion: float
tiempo: float
velocidad_final_ms: float
velocidad_final_kmh: float

# Ejercicio Secuencial 1: Velocidad final de un auto

velocidad_inicial_kmh = float(input("Ingrese la velocidad inicial en km/h: "))
aceleracion = float(input("Ingrese la aceleración en m/s²: "))
tiempo = float(input("Ingrese el tiempo transcurrido en segundos: "))

velocidad_inicial_ms = velocidad_inicial_kmh / 3.6

velocidad_final_ms = velocidad_inicial_ms + aceleracion * tiempo
velocidad_final_kmh = velocidad_final_ms * 3.6

print("La velocidad final del auto es:", round(velocidad_final_ms, 2), "m/s")
print("La velocidad final del auto es:", round(velocidad_final_kmh, 2), "km/h")