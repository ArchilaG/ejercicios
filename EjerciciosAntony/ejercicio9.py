"""
Supermercado “AhorroMax” — Descuentos y envío

Cada producto cuesta $2.000.

Reglas:

        30 unidades → 15% descuento

        10 unidades → 5% descuento

    Si el total después del descuento es < $50.000 → agregar $5.000 de envío

Calcular total final.
"""

print("=====Supermercado “AhorroMax” — Descuentos y envío=====")

unidad = int(input("Ingrese la unidades que a comprado \n"))



envio = 5000

if unidad >= 30:
    
    
    subtotal = unidad * 2000
    
    if subtotal > 50000:
        
        total = subtotal*(1 - 0.15)
        
        masEnvio = total+envio
        print(f"El total de su compra  mas el envio es de: {masEnvio}")
    elif subtotal < 50000:
         
        
          total = subtotal*(1 - 0.15)
        
        
          print(f"El total de su compra  mas el envio es de: {total}")
elif unidad >= 10 and unidad < 30:
    
    
    subtotal = unidad * 2000
    
    if subtotal > 50000:
        
        total = subtotal*(1 - 0.05)
        
        masEnvio = total+envio
        print(f"El total de su compra  mas el envio es de: {masEnvio}")
    elif subtotal < 50000:
        
        
          total = subtotal*(1 - 0.05)
        
        
          print(f"El total de su compra  mas el envio es de: {total}")
else:
    print("Ingrese una cantidad valida")