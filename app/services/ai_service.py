import os
from dotenv import load_dotenv

load_dotenv()

USE_OPENAI = False  # 👈 CAMBIA A True si vuelves a tener créditos

if USE_OPENAI:
    from openai import OpenAI
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def classify_and_summarize(message: str):

    if USE_OPENAI:
        try:
            prompt = f"""
            Clasifica el siguiente mensaje en una sola categoría exacta:
            Ventas, Soporte, Información o Spam.

            Devuelve el resultado en el siguiente formato:

            Categoria: <categoria>
            Resumen: <resumen en máximo 2 líneas>

            Mensaje:
            {message}
            """

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}]
            )

            result = response.choices[0].message.content

            category = "Información"
            summary = message[:120]

            for line in result.split("\n"):
                if "Categoria:" in line:
                    category = line.replace("Categoria:", "").strip()
                if "Resumen:" in line:
                    summary = line.replace("Resumen:", "").strip()

            return category, summary

        except Exception as e:
            print("OpenAI no disponible, usando fallback local:", e)

    #Fallback inteligente local
    message_lower = message.lower()

    if any(word in message_lower for word in ["comprar", "precio", "cotización", "adquirir"]):
        category = "Ventas"
    elif any(word in message_lower for word in ["error", "ayuda", "soporte", "problema"]):
        category = "Soporte"
    elif any(word in message_lower for word in ["gratis", "oferta milagro", "haz clic aquí"]):
        category = "Spam"
    else:
        category = "Información"

    summary = message[:120]

    return category, summary