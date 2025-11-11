"""
Heladería “Frosty” — Sabor y topping

Sabores y precios:

    chocolate → $4.000
    vainilla → $3.500

Opcional: topping cuesta $1.000.

Si el usuario ingresa un sabor que no existe, mostrar "Sabor no disponible".
Si el sabor es válido, preguntar si quiere topping y calcular total.

"""

print("=====Heladería “Frosty” — Sabor y topping=====")

sabor = input("¡Ingrese el sabor que desea! :D \n").lower()


if sabor== "vainilla":
    
    topping = input("¿Quieres Topping? Solo responder si o no. \n").lower()
    

    if topping == "si":
        vainilla = 3500
        toppingPrecio = 1000
        total = toppingPrecio+vainilla
        print("=======TOTAL MAS TOPPING========")
        print(f"{total}")
    elif topping == "no":
        total = 3500
        print("=======TOTAL SIN TOPPING========")
        print(f"{total}")

elif sabor == "chocolate":
    topping = input("¿Quieres Topping? Solo responder si o no. \n").lower()
    

    if topping == "si":
        chocolate = 4000
        toppingPrecio = 1000
        total = toppingPrecio+chocolate
        print("=======TOTAL MAS TOPPING========")
        print(f"{total}")
    elif topping == "no":
        total = 4000
        print("=======TOTAL SIN TOPPING========")
        print(f"{total}")
else:
    print("Sabor no disponible, ingrese bien esa vaina")