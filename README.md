# Chatbot de soporte para una tienda online de plomería

Challenge Alura - Proyecto basado en documentos de soporte y operaciones de una tienda online de plomería.

## 🔨 Funcionalidades del proyecto

Este repositorio contiene un asistente virtual interactivo que utiliza una arquitectura RAG (Retrieval-Augmented Generation) para responder preguntas frecuentes sobre:

- tiempos y costos de envío
- políticas de reembolso y devoluciones
- métodos de pago
- soporte general del ecommerce

## ✔️ Técnicas y tecnologías utilizadas

Las técnicas y tecnologías utilizadas son:

- Programación en Python
- Uso de la API Gemini
- Uso del framework LangChain
- Cadenas simples
- Recuperación aumentada por generación (RAG)
- Indexación vectorial con FAISS
- Embeddings locales con Hugging Face

## 🛠️ Abrir y ejecutar el proyecto

Después de descargar el proyecto, puedes abrirlo con Visual Studio Code. A continuación, es necesario preparar tu entorno.

### venv en Windows:

```bash
python -m venv .venv-gemini-3
.\.venv-gemini-3\Scripts\activate
```

### venv en Mac/Linux:

```bash
python3 -m venv .venv-gemini-3
source .venv-gemini-3/bin/activate
```

Después, instala los paquetes utilizando:

```bash
pip install -r requirements.txt
```

## 🔑 Generar API_KEY y asociarla al archivo .env

```python
GEMINI_API_KEY = "TU_API_KEY_AQUÍ"
OPENAI_API_KEY = "TU_API_KEY_AQUÍ"  # opcional
```

## 📁 Estructura del proyecto

```text
ChallengeAlura/
├── app.py
├── chatbot.py
├── my_helper.py
├── my_keys.py
├── requirements.txt
├── README.md
└── datos/
    ├── Guia_de_Tiempos_y_Costos_de_Envio_ApaFix.pdf
    ├── Politica_de_Reembolsos_y_Devoluciones_ApaFix.pdf
    └── Preguntas_Frecuentes_sobre_Metodos_de_Pago_ApaFix.pdf
```

## ▶️ Ejecutar la aplicación

```bash
python app.py
```

## 🌐 Interfaz web sencilla

Se agregó una interfaz web simple basada en FastAPI para probar el chatbot desde el navegador.

### Ejecutar la interfaz

```bash
uvicorn app_web:app --host 0.0.0.0 --port 8000
```

Luego abre en tu navegador:

```text
http://localhost:8000
```

## 💬 Ejemplos de preguntas

- ¿Cuáles son los tiempos mínimos de entrega?
- ¿Cuál es la política de devoluciones?
- ¿Qué métodos de pago aceptan?
- ¿Cómo funciona el soporte de la tienda?

## 💬 Chatbot funcionando en local

<img width="868" height="402" alt="Captura de pantalla 2026-07-26 214327" src="https://github.com/user-attachments/assets/0ba9502b-c7f2-4ce7-8ad6-6af59ea69bbe" />


## 💬 Despliegue del chatbot en OCI
<img width="1915" height="747" alt="image" src="https://github.com/user-attachments/assets/e61c2f6a-d60f-4c01-a090-ba8c09d3088e" />
<img width="1907" height="1002" alt="Captura de pantalla 2026-07-27 000621" src="https://github.com/user-attachments/assets/16f1f967-0ca7-4947-82d2-f3f35631822c" />
<img width="1917" height="1198" alt="Captura de pantalla 2026-07-27 000608" src="https://github.com/user-attachments/assets/4f02e442-9f75-4d80-beb9-a97e800093f3" />
<img width="1037" height="790" alt="image" src="https://github.com/user-attachments/assets/b7bf154c-bdba-4baf-abc0-690db36289ac" />
