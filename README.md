# Título del proyecto

Challenge Alura Emmanuel Montiel Mendieta

## 🔨 Funcionalidades del proyecto

Repositorio de Agente Asistente para dudas de E-Comerce, armado como parte del Challenge de Alura Latam. Es un asistente virtual interactivo que utiliza una arquitectura RAG (Retrieval-Augmented Generation) con el fin de resolver las dudas de los clientes sobre temas de ren

## ✔️ Técnicas y tecnologías utilizadas

Las técnicas y tecnologías utilizadas son:

- Programación en Python  
- Uso de la API Gemini  
- Uso del framework LangChain  
- Cadenas simples  
- Agente orquestador  
- Agente como herramientas  

## 🛠️ Abrir y ejecutar el proyecto

Después de descargar el proyecto, puedes abrirlo con Visual Studio Code. A continuación, es necesario preparar tu entorno. Para ello:

### venv en Windows:

```bash
python -m venv .venv-gemini-3
.\.venv-gemini-3\Scripts\activate
````

### venv en Mac/Linux:

```bash
python3 -m venv .venv-gemini-3
source .venv-gemini-3/bin/activate
```

Después, instala los paquetes utilizando:

```bash
pip install -r requirements.txt
```

## 🔑 Generar API\_KEY y asociarla al archivo .env

```python
GEMINI_API_KEY = "TU_API_KEY_AQUÍ"
COHERE_API_KEY = "TU_API_KEY_AQUÍ"
```
