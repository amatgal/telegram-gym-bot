def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)

    if imc < 18.5:
        estado = "Delgadez"
    elif imc < 25:
        estado = "Peso saludable"
    elif imc < 30:
        estado = "Sobrepeso"
    else:
        estado = "Obesidad"

    return round(imc, 2), estado


def calcular_calorias(peso, objetivo):
    if objetivo.lower() == "volumen":
        return peso * 35
    elif objetivo.lower() == "déficit":
        return peso * 25
    else:
        return peso * 30


def generar_plan_nutricional(peso, objetivo):
    calorias = calcular_calorias(peso, objetivo)
    proteinas = peso * 2

    plan = f"""
PLAN NUTRICIONAL PERSONALIZADO
Objetivo: {objetivo}

Calorías diarias: {int(calorias)} kcal
Proteínas diarias: {int(proteinas)} g

Distribución recomendada:
- Desayuno: 25%
- Comida: 35%
- Cena: 25%
- Snacks: 15%
"""
    return plan


def generar_rutina(objetivo, condicion):
    if condicion.lower() == "fuerte":
        repeticiones = "6-8 reps pesadas"
    else:
        repeticiones = "12-15 reps moderadas"

    rutina = f"""
RUTINA SEMANAL PERSONALIZADA

Lunes: Pecho + Tríceps ({repeticiones})
Martes: Espalda + Bíceps ({repeticiones})
Miércoles: Pierna ({repeticiones})
Jueves: Hombro + Abdomen ({repeticiones})
Viernes: Full Body ({repeticiones})

Descanso: Sábado y Domingo
"""
    return rutina
