import os
import telebot
from telebot.types import ReplyKeyboardMarkup
from storage import guardar_usuario, obtener_usuario, guardar_peso, obtener_historial
from logic import generar_plan_nutricional, generar_rutina, calcular_imc
from chart_generator import generar_grafica
from pdf_generator import generar_pdf

BOT_TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)

estado = {}

def menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("Ver Historial", "Ver Gráfica")
    markup.row("Exportar PDF", "Calcular IMC")
    return markup

@bot.message_handler(commands=["start"])
def start(msg):
    estado[msg.chat.id] = "peso_actual"
    bot.send_message(msg.chat.id, "Bienvenido 💪\n¿Cuál es tu peso actual en kg?")

@bot.message_handler(func=lambda m: True)
def flujo(msg):
    chat_id = msg.chat.id
    user_state = estado.get(chat_id)

    if user_state == "peso_actual":
        guardar_peso(chat_id, float(msg.text))
        estado[chat_id] = "peso_objetivo"
        bot.send_message(chat_id, "¿Qué peso quieres alcanzar?")
        return

    if user_state == "peso_objetivo":
        guardar_usuario(chat_id, {"peso_objetivo": float(msg.text)})
        estado[chat_id] = "objetivo"
        bot.send_message(chat_id, "¿Quieres Volumen, Déficit o Mantenimiento?")
        return

    if user_state == "objetivo":
        guardar_usuario(chat_id, {"objetivo": msg.text})
        estado[chat_id] = "condicion"
        bot.send_message(chat_id, "¿Quieres estar Fuerte o Definido?")
        return

    if user_state == "condicion":
        guardar_usuario(chat_id, {"condicion": msg.text})
        estado[chat_id] = None

        usuario = obtener_usuario(chat_id)
        historial = obtener_historial(chat_id)
        peso_actual = historial[-1]["peso"]

        plan = generar_plan_nutricional(peso_actual, usuario["objetivo"])
        rutina = generar_rutina(usuario["objetivo"], usuario["condicion"])

        bot.send_message(chat_id, plan)
        bot.send_message(chat_id, rutina, reply_markup=menu())
        return

    if msg.text == "Ver Historial":
        datos = obtener_historial(chat_id)
        if not datos:
            bot.send_message(chat_id, "No hay datos.")
            return

        texto = "HISTORIAL DE PESO\n\n"
        for r in datos:
            texto += f"{r['fecha']} - {r['peso']} kg\n"

        bot.send_message(chat_id, texto)
        return

    if msg.text == "Ver Gráfica":
        ruta = generar_grafica(obtener_historial(chat_id), chat_id)
        if ruta:
            bot.send_photo(chat_id, open(ruta, "rb"))
        else:
            bot.send_message(chat_id, "No hay datos.")
        return

    if msg.text == "Exportar PDF":
        ruta = generar_pdf(obtener_historial(chat_id), chat_id)
        if ruta:
            bot.send_document(chat_id, open(ruta, "rb"))
        else:
            bot.send_message(chat_id, "No hay datos.")
        return

    if msg.text == "Calcular IMC":
        estado[chat_id] = "imc"
        bot.send_message(chat_id, "Introduce tu altura en metros (ej: 1.75)")
        return

    if user_state == "imc":
        altura = float(msg.text)
        historial = obtener_historial(chat_id)
        if not historial:
            bot.send_message(chat_id, "No hay peso registrado.")
            return

        peso = historial[-1]["peso"]
        imc, estado_imc = calcular_imc(peso, altura)
        bot.send_message(chat_id, f"IMC: {imc}\nEstado: {estado_imc}")
        estado[chat_id] = None
        return

bot.infinity_polling()
