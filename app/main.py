from fastapi import FastAPI
from dotenv import load_dotenv
from app.database import client
from app.routes import clientes

load_dotenv()

app = FastAPI()

app.include_router(clientes.router)

@app.on_event("startup")
async def startup_db():
    try:
        await client.admin.command("ping")
        print("✅ Conectado a MongoDB correctamente")
    except Exception as e:
        print(f"❌ Error conectando a MongoDB: {e}")

@app.get("/health")
async def health_check():
    return {"status": "ok", "mensaje": "API funcionando correctamente"}