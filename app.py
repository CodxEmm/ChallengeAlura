from chatbot import ChatbotApaFix


if __name__ == "__main__":
    chatbot = ChatbotApaFix()
    print("Hola, soy tu asistente de ApaFix. Escribe 'salir' para terminar.")
    while True:
        pregunta = input("Tú: ")
        if pregunta.strip().lower() in {"salir", "exit", "quit"}:
            print("Asistente: ¡Hasta luego!")
            break
        print(f"Asistente: {chatbot.responder(pregunta)}\n")
