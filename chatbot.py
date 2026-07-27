from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from my_helper import cargar_documentos_pdf, crear_base_conocimiento, preparar_contexto
from my_keys import GEMINI_API_KEY


class ChatbotApaFix:
    def __init__(self):
        documentos = cargar_documentos_pdf()
        self.retriever = crear_base_conocimiento(documentos)
        self.llm = ChatGoogleGenerativeAI(
            api_key=GEMINI_API_KEY,
            model="gemini-1.5-flash",
            temperature=0.2,
        )
        self.prompt = ChatPromptTemplate.from_messages([
            (
                "system",
                "Eres un asistente de soporte de una tienda online de plomería. Responde usando solo la documentación proporcionada. "
                "Si no encuentras la respuesta, indica que no tienes esa información y sugiere contactar a soporte.",
            ),
            ("human", "Contexto:\n{context}\n\nPregunta: {input}"),
        ])

    def responder(self, pregunta):
        docs = self.retriever.invoke(pregunta)
        contexto = preparar_contexto(docs)
        chain = self.prompt | self.llm
        respuesta = chain.invoke({"context": contexto, "input": pregunta})
        return respuesta.content


def main():
    if not GEMINI_API_KEY:
        raise RuntimeError("Define GEMINI_API_KEY en my_keys.py o en las variables de entorno")

    chatbot = ChatbotApaFix()
    print("Hola, soy tu asistente de ApaFix. Escribe 'salir' para terminar.")
    while True:
        pregunta = input("Tú: ")
        if pregunta.strip().lower() in {"salir", "exit", "quit"}:
            print("Asistente: ¡Hasta luego!")
            break
        print(f"Asistente: {chatbot.responder(pregunta)}\n")


if __name__ == "__main__":
    main()
