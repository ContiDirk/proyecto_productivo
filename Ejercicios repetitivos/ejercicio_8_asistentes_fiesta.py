edad: int
sexo: str
respuesta: str
total_personas: int
hombres: int
mujeres: int
suma_edad_hombres: int
suma_edad_mujeres: int
promedio_hombres: float
promedio_mujeres: float
edad_mayor: int
edad_menor: int

# Ejercicio Repetitivo 8: Asistentes a una fiesta

total_personas = 0
hombres = 0
mujeres = 0
suma_edad_hombres = 0
suma_edad_mujeres = 0
edad_mayor = 0
edad_menor = 0

while True:
    edad = int(input("Ingrese la edad de la persona: "))
    sexo = input("Ingrese el sexo de la persona (M/F): ").upper()

    total_personas += 1

    if total_personas == 1:
        edad_mayor = edad
        edad_menor = edad
    else:
        if edad > edad_mayor:
            edad_mayor = edad
        if edad < edad_menor:
            edad_menor = edad

    if sexo == "M":
        hombres += 1
        suma_edad_hombres += edad
    elif sexo == "F":
        mujeres += 1
        suma_edad_mujeres += edad
    else:
        print("Sexo no válido. No se contará como hombre ni mujer.")

    respuesta = input("¿Desea registrar otra persona? (SI/NO): ").upper()

    if respuesta != "SI":
        break

promedio_hombres = suma_edad_hombres / hombres if hombres > 0 else 0
promedio_mujeres = suma_edad_mujeres / mujeres if mujeres > 0 else 0

print("\nResultados:")
print("Total de personas que asistieron:", total_personas)
print("Cantidad de hombres:", hombres)
print("Cantidad de mujeres:", mujeres)
print("Promedio de edad de hombres:", round(promedio_hombres, 2))
print("Promedio de edad de mujeres:", round(promedio_mujeres, 2))
print("Edad menor:", edad_menor)
print("Edad mayor:", edad_mayor)
