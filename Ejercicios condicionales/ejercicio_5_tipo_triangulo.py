lado1: float
lado2: float
lado3: float
perimetro: float
semiperimetro: float
area: float

# Ejercicio Condicional 5: Tipo de triángulo

lado1 = float(input("Ingrese el primer lado del triángulo: "))
lado2 = float(input("Ingrese el segundo lado del triángulo: "))
lado3 = float(input("Ingrese el tercer lado del triángulo: "))

if lado1 + lado2 > lado3 and lado1 + lado3 > lado2 and lado2 + lado3 > lado1:

    if lado1 == lado2 and lado2 == lado3:
        perimetro = lado1 + lado2 + lado3
        print("El triángulo es equilátero.")
        print("El perímetro del triángulo es:", round(perimetro, 2))

    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print("El triángulo es isósceles.")

        if lado1 == lado2:
            print("Los lados iguales son lado 1 y lado 2.")
        elif lado1 == lado3:
            print("Los lados iguales son lado 1 y lado 3.")
        else:
            print("Los lados iguales son lado 2 y lado 3.")

    else:
        semiperimetro = (lado1 + lado2 + lado3) / 2
        area = (
            semiperimetro
            * (semiperimetro - lado1)
            * (semiperimetro - lado2)
            * (semiperimetro - lado3)
        ) ** 0.5

        print("El triángulo es escaleno.")
        print("El área del triángulo es:", round(area, 2))

else:
    print("Los lados ingresados no forman un triángulo válido.")
