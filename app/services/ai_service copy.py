import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def classify_and_summarize(message: str):
    prompt = f"""
    Clasifica el siguiente mensaje en una sola categoría:
    Ventas, Soporte, Información o Spam.

    Luego genera un resumen en máximo 2 líneas.

    Mensaje:
    {message}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    result = response.choices[0].message.content

    return result