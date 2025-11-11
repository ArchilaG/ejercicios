"""
Librería “El Saber” — Descuento estudiante + cupón

Libro cuesta $25.000.

    Si es estudiante → 15% descuento
    Si además tiene cupón "LIBRO10" → 10% adicional sobre el valor ya descontado

Validar:

    Si no es estudiante, el cupón no aplica.
    Si ingresa cupón incorrecto, ignorarlo.

Mostrar total.



"""

print("===== Librería 'El Saber' — Descuento estudiante + cupón =====")

print("¿Eres estudiante?")
student = input("SI/NO \n").upper()

LIBRO_PRECIO = 25000

if student == "SI":
    descuento = 0.15
    cuponDescuento = 0.10
    precioDescuento = LIBRO_PRECIO * (1 - descuento)
    
    cupon = input("Ingrese el cupón \n").upper()

    if cupon == "LIBRO10":
        total = precioDescuento * (1 - cuponDescuento)
        print(f"El valor total le quedó en: ${total:.0f}")
    else:
        print(f"Código del cupón incorrecto, el total ha sido de: ${precioDescuento:.0f}")

elif student == "NO":
    print(f"El libro le quedó en: ${LIBRO_PRECIO}")
    
    cupon = input("Ingrese el cupón \n").upper()

    if cupon == "LIBRO10":
        print("El cupón no aplica si no es estudiante.")
        print(f"El total ha sido de: ${LIBRO_PRECIO}")
    else:
        print(f"Código del cupón incorrecto, el total ha sido de: ${LIBRO_PRECIO}")

