"""
Pedir la edad del cliente:
Edad 	Precio
< 5 años 	Entrada gratis
5 a 11 	$5.000
12 a 59 	$8.000
≥ 60 	$4.000 (descuento adulto mayor)

Mostrar el precio.
Si la edad es negativa, mostrar error.

"""

edad = int(input("Ingrese la edad: \n"))
cantidad = int(input("¿Cuantos integrantes iran? \n"))

if edad < 5 and edad >= 0:
    print("No tienes nada que pagar porque tienes entrada gratis")
elif edad >= 5 and edad <= 11:
    precio = 5000
    total = precio * cantidad
    print(f"Debes pagar en total: {total}")
elif edad >= 12 and edad <= 59:
    precio = 8000
    total = precio * cantidad 
    print(f"Debes pagar en total: {total}")
elif edad >= 60:
    precio = 4000
    total = precio * cantidad
    print(f"Tiene un descuento por adulto mayor entonces le quedaria en: {total}")
elif edad < 0 :
    print("ERROR")