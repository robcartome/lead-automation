from fastapi import FastAPI, HTTPException
from app.schemas import LeadSchema
from app.services.ai_service import classify_and_summarize
from app.services.sheets_service import email_exists, save_lead
from app.services.email_service import send_email

app = FastAPI()

@app.post("/webhook/lead")
def receive_lead(lead: LeadSchema):
    try:
        if not lead.email or not lead.name or not lead.message:
            raise HTTPException(status_code=400, detail="Todos los campos son obligatorios")
        # mensaje en consola
        print(f"Nuevo lead recibido: {lead.name} - {lead.email}")
        # Validación ya hecha por Pydantic

        if email_exists(lead.email):
            raise HTTPException(status_code=400, detail="Lead duplicado, ya existe en la base de datos")

        category, summary = classify_and_summarize(lead.message)

        if "Ventas" in category:
            category = "Ventas"
            priority = "Media"
        elif "Soporte" in category:
            category = "Soporte"
            priority = "Alta"
        elif "Spam" in category:
            category = "Spam"
            priority = "Baja"
        else:
            category = "Información"
            priority = "Media"

        save_lead(lead.name, lead.email, category, priority, summary)
        send_email(lead.email, category)

        return {"status": "Lead procesado con IA correctamente"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error procesando lead: {str(e)}")