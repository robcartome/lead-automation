def classify_and_summarize(message: str):
    message_lower = message.lower()

    if any(word in message_lower for word in ["comprar", "precio", "cotización", "adquirir"]):
        category = "Ventas"
        priority = "Media"
    elif any(word in message_lower for word in ["error", "ayuda", "soporte", "problema"]):
        category = "Soporte"
        priority = "Alta"
    elif any(word in message_lower for word in ["gratis", "oferta milagro", "haz clic aquí"]):
        category = "Spam"
        priority = "Baja"
    else:
        category = "Información"
        priority = "Media"

    summary = message[:120]

    return category, summary, priority