import json
import os
from datetime import datetime

DATA_FILE = "data/usuarios.json"

def cargar_datos():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except:
            return {}

def guardar_datos(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def guardar_usuario(chat_id, datos_usuario):
    data = cargar_datos()
    chat_id = str(chat_id)

    if chat_id not in data:
        data[chat_id] = {}

    data[chat_id].update(datos_usuario)
    guardar_datos(data)

def obtener_usuario(chat_id):
    data = cargar_datos()
    return data.get(str(chat_id), {})

def guardar_peso(chat_id, peso):
    data = cargar_datos()
    chat_id = str(chat_id)

    if chat_id not in data:
        data[chat_id] = {}

    if "pesos" not in data[chat_id]:
        data[chat_id]["pesos"] = []

    data[chat_id]["pesos"].append({
        "fecha": datetime.now().strftime("%Y-%m-%d"),
        "peso": peso
    })

    guardar_datos(data)

def obtener_historial(chat_id):
    data = cargar_datos()
    return data.get(str(chat_id), {}).get("pesos", [])
