"""
Pedir cuántos días entrenó esta semana.

    ≥ 4 días → "¡Excelente disciplina!" + gana 1 punto de energía
    2 o 3 → "Bien, pero puedes dar más"
    0 o 1 → "No aflojes, tú puedes mejorar"

Mostrar mensaje y si aplica, los puntos ganados.


"""

days = int(input("¿Cuantos dias a entrenado esta semana? \n"))
PUNTOS = 1
if days >= 4:
    total = PUNTOS * days
    print(f"¡Excelente disciplina!, has ganado {total} puntos")
elif days >= 2 and days <= 3:
    total = PUNTOS * days
    print(f"Bien, pero puedes dar más, has ganado {total} puntos")
elif days <= 1 and days >= 0:
    total = PUNTOS * days
    print(f"No aflojes, tú puedes mejorar, has ganado {total} punto")
