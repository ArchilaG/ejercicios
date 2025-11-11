"""
Empresa “TecnoPlus” — Evaluación compuesta

El usuario ingresa dos notas (0.0 - 5.0):

    Prueba técnica (70%)
    Prueba lógica (30%)

Cálculo: nota_final = (tecnica * 0.7) + (logica * 0.3)

Condiciones:

    nota_final ≥ 3 → “Aprobado”
    2 ≤ nota_final < 3 → “Revisión”
    < 2 → “Reprobado”

Validar que las notas estén en rango.

"""

print("====TECNO PLUS====")

notaTenicna = float(input("Ingrese la nota tecnica: \n"))
notaLogiga = float(input("Ingrese la nota logica: \n"))

notaFinal = (notaTenicna * 0.7) + (notaLogiga * 0.3)

if notaFinal >= 3:
    print(f"¡Aprobado! {notaFinal}")
elif notaFinal >=  2 or notaFinal < 3:
    print(f"Revision {notaFinal}")
elif notaFinal < 2:
    print(f"Reprobado {notaFinal}")
elif notaFinal > 5:
    print("ERROR")