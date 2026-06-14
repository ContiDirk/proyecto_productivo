materias: int
promedio: float
costo_materia: float
colegiatura: float
mitad_cursos: float
descuento: float
total_pagar: float

# Ejercicio Condicional 4: Colegiatura de alumno

materias = int(input("Ingrese el número de materias que cursa: "))
promedio = float(input("Ingrese el promedio obtenido en el último periodo: "))

costo_materia = 100
colegiatura = materias * costo_materia

if promedio >= 18:
    mitad_cursos = materias / 2
    descuento = (mitad_cursos * costo_materia) * 0.50
else:
    descuento = 0

total_pagar = colegiatura - descuento

print("Colegiatura sin descuento: S/", round(colegiatura, 2))
print("Descuento aplicado: S/", round(descuento, 2))
print("Total a pagar: S/", round(total_pagar, 2))
