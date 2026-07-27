from chatbot import ChatbotApaFix


def test_respuesta_local_para_entregas():
    chatbot = ChatbotApaFix()
    respuesta = chatbot._respuesta_local(
        "¿cuál es el tiempo mínimo de entrega?",
        "Guía de tiempos y costos de envío. Entregas en 24 horas en zonas prioritarias.",
    )
    assert "24 horas" in respuesta
