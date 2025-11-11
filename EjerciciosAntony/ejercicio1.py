"""
1. Panadería de Don Pancho — Descuentos por cantidades

La panadería de Don Pancho vende pan a $300 cada uno.

Reglas:

    Si compra más de 20 panes → 10% descuento
    Si compra más de 50 panes → 20% descuento
    Si ingresa una cantidad negativa, mostrar "Cantidad inválida"

Calcular y mostrar el total.

"""


unidad = int(input("¿Cuantos panes comprara?: \n"))

PAN = 300

if unidad > 20 and unidad <= 50:
    descuento = unidad*PAN

    total = descuento*0.9
    print(f"Su compra mas el descuento a sido de: {total}")
elif unidad > 50:
    descuento = unidad*PAN

    total = descuento*0.8
    print(f"Su compra mas el descuento a sido de: {total}")
elif unidad < 0:
    print("Cantidad invalida compa")
else:
    total = unidad*PAN
    print(f"Su total a sido de: {total}")


