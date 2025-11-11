"""
Club “Noche Estelar” — Acceso + validación documento

Pedir edad y documento.

Reglas:

    Edad ≥ 18 → puede entrar solo si tiene documento.
    Si la edad < 18 → "Entrada denegada"
    Si tiene 18 o más pero no tiene documento → "Debe presentar documento"



"""
import time

edad = int(input("Ingrese la edad \n"))

if edad >= 18:
    
    print("¿Tienes el documento? \n")
    id = input("SI/NO \n").lower()

    if id == "si":
        print("Acceso concedido")
    elif id == "no":
        print("ENTRADA NEGADA")


elif edad < 18 :

    print("ENTRADA NEGADA")

else:
    print("Da una respuesta correcta")