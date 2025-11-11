"""
. Restaurante “El Sabor Colombiano” — Menú + bebida opcional + IVA

Menú: $12.000

Opciones bebida:

    sí → $3.000
    no → $0

Luego aplicar IVA del 8% al total final.
Mostrar valor con IVA incluido.

"""
print("===Restaurante “El Sabor Colombiano” — Menú + bebida opcional + IVA===")


print("¿Quiere aplicar la bebida al menu?")
drink = input("SI/NO \n").upper()

menu = 12000
IVA = 0.08
if drink == "SI":
    drink = 3000
    subTotal = (menu + drink)
    total = round(subTotal * (1+IVA),)
    print(f"La comida + bebida le quedo en: {subTotal}")
    print(f"EL menu mas el IVA le quedo en: {total}")

elif  drink == "NO":
    subTotal = menu
    total = round(subTotal*(1+IVA),)
    print(f"EL menu sin la bebida le quedo en: {total}")