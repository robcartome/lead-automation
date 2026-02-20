import os
import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

def send_email(to_email, category):
    subject = f"Respuesta automática - {category}"

    messages = {
        "Ventas": "Gracias por tu interés comercial.",
        "Soporte": "Tu solicitud de soporte fue recibida.",
        "Información": "Te enviamos la información solicitada.",
    }

    if category == "Spam":
        return

    body = messages.get(category, "Gracias por contactarnos.")

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = os.getenv("EMAIL_USER")
    msg["To"] = to_email

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(os.getenv("EMAIL_USER"), os.getenv("EMAIL_PASS"))
        server.send_message(msg)