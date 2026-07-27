from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI

from my_helper import cargar_documentos_pdf, crear_base_conocimiento, preparar_contexto
from my_keys import GEMINI_API_KEY, OPENAI_API_KEY


class ChatbotApaFix:
    def __init__(self):
        documentos = cargar_documentos_pdf()
        self.retriever = crear_base_conocimiento(documentos)
        self.prompt = ChatPromptTemplate.from_messages([
            (
                "system",
                "Eres un asistente de soporte de una tienda online de plomería. Responde usando solo la documentación proporcionada. "
                "Si no encuentras la respuesta, indica que no tienes esa información y sugiere contactar a soporte.",
            ),
            ("human", "Contexto:\n{context}\n\nPregunta: {input}"),
        ])

        self.llm = None
        if OPENAI_API_KEY:
            try:
                self.llm = ChatOpenAI(
                    api_key=OPENAI_API_KEY,
                    model="gpt-4o-mini",
                    temperature=0.2,
                )
            except Exception:
                self.llm = None
        if self.llm is None and GEMINI_API_KEY:
            try:
                self.llm = ChatGoogleGenerativeAI(
                    api_key=GEMINI_API_KEY,
                    model="gemini-3.5-flash-lite",
                    temperature=0.2,
                )
            except Exception:
                self.llm = None

    def responder(self, pregunta):
        docs = self.retriever.invoke(pregunta)
        contexto = preparar_contexto(docs)

        if self.llm is None:
            return "No hay un modelo de lenguaje disponible en este momento. Configura GEMINI_API_KEY o OPENAI_API_KEY para continuar."

        chain = self.prompt | self.llm
        try:
            respuesta = chain.invoke({"context": contexto, "input": pregunta})
            return respuesta.content
        except Exception as exc:
            return f"No pude completar la respuesta en este momento. Detalle técnico: {exc}"


def main():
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
