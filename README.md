# 🏋️ GymBot Pro - Telegram Fitness Assistant

GymBot Pro es un bot de Telegram desarrollado en Python y Docker que genera planes personalizados de entrenamiento y nutrición en función de los objetivos del usuario.

El bot permite:

- Registrar peso actual y objetivo
- Elegir tipo de dieta (Volumen, Déficit, Mantenimiento)
- Elegir condición física deseada (Fuerte o Definido)
- Generar plan nutricional personalizado
- Generar rutina semanal adaptada
- Guardar historial de pesos
- Generar gráfica automática del progreso
- Exportar historial a PDF
- Calcular IMC y clasificar el estado físico

---

## 🧠 Tecnologías utilizadas

- Python 3.10
- pyTelegramBotAPI
- Matplotlib
- ReportLab
- Docker
- JSON como almacenamiento persistente

---

## ⚙️ Funcionamiento del bot

### Flujo principal

1. Usuario ejecuta `/start`
2. El bot solicita:
   - Peso actual
   - Peso objetivo
   - Tipo de objetivo nutricional
   - Condición física deseada
3. El bot genera:
   - Plan nutricional personalizado
   - Rutina semanal personalizada
4. Se activa menú interactivo con botones:

- Ver Historial
- Ver Gráfica
- Exportar PDF
- Calcular IMC

---

## 🐳 Instalación y ejecución con Docker (Ubuntu)

### 1️⃣ Clonar repositorio

   git clone https://github.com/amatgal/telegram-gym-bot.git
   cd telegram-gym-bot

---

### 2️⃣ Crear token.txt

Crear archivo:
   Contenido:
       BOT_TOKEN=TU_TOKEN_AQUI

---

### 3️⃣ Construir imagen Docker

   docker build -t gymbot-pro

---

### 4️⃣ Ejecutar contenedor

   docker run -d --env-file token.txt --name gymbot gymbot-pro

---

### 5️⃣ Verificar ejecución

   docker ps


Si aparece el contenedor en ejecución → el bot está funcionando.

---

## 🧮 Cálculo de IMC

El IMC se calcula mediante la fórmula:

IMC = peso / (altura²)


Clasificación:

- < 18.5 → Delgadez
- 18.5 - 24.9 → Peso saludable
- 25 - 29.9 → Sobrepeso
- ≥ 30 → Obesidad

---

## 📊 Generación de gráfica

Se utiliza Matplotlib en modo no interactivo (Agg) para generar imágenes PNG con la evolución del peso del usuario.

Las gráficas se almacenan temporalmente en:

data/progreso_<chat_id>.png

---

## 📄 Generación de PDF

Se utiliza ReportLab para generar un documento PDF con tabla del historial de peso.

Los archivos se almacenan temporalmente en:

data/progreso_<chat_id>.pdf

---

## 💾 Persistencia de datos

Los datos de usuarios se almacenan en:

data/usuario.json


Estructura ejemplo:

```json
{
  "123456789": {
    "peso_objetivo": 75,
    "objetivo": "Volumen",
    "condicion": "Fuerte",
    "pesos": [
      {
        "fecha": "2026-02-24",
        "peso": 80
      }
    ]
  }
}
