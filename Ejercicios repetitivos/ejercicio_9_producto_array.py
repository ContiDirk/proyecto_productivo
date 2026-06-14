numeros: list[int]
producto: int
numero: int

# Ejercicio Repetitivo 9: Producto utilizando arrays

numeros = list(range(100, 0, -2))
producto = 1

for numero in numeros:
    producto *= numero

print("Lista de números:")
print(numeros)

print("\nProducto final:")
print(producto)
