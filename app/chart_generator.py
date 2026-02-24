import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def generar_grafica(historial, chat_id):
    if not historial:
        return None

    fechas = [r["fecha"] for r in historial]
    pesos = [r["peso"] for r in historial]

    plt.figure()
    plt.plot(fechas, pesos)
    plt.xlabel("Fecha")
    plt.ylabel("Peso (kg)")
    plt.title("Progreso de Peso")
    plt.xticks(rotation=45)
    plt.tight_layout()

    ruta = f"data/progreso_{chat_id}.png"
    plt.savefig(ruta)
    plt.close()

    return ruta
