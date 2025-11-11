"""
Parqueadero “RapidCar” — Tarifa escalonada

Tarifa:

    0 a 5 horas: $2.000 x hora

        5 horas: $2.000 x hora + multa fija de $5.000

Validar horas:

    No permitir números negativos.

Mostrar valor tota

"""

print("===Parqueadero “RapidCar” — Tarifa escalonada===")

hours = int(input("Ingrese las horas que a estado el vehiculo \n"))

MULTA = 5000

if hours >= 0 and hours <= 5:
    total = hours*2000
    print(f"Su tarifa total a sido de: {total}")
elif hours >= 5:
    total = hours*2000+MULTA
    print(f"Su tarifa total a sido de: {total}")
elif hours<0:
    print("No se permiten numeros negativos")