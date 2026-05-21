from fastapi import APIRouter
from app.database import db

router = APIRouter()

@router.get("/dashboard")
async def dashboard():
    total_clientes = await db.clientes.count_documents({})
    total_equipos = await db.equipos.count_documents({})
    total_alertas = await db.alertas.count_documents({})
    alertas_activas = await db.alertas.count_documents({"activa": True})
    total_telemetria = await db.telemetria.count_documents({})

    return {
        "resumen": {
            "total_clientes": total_clientes,
            "total_equipos": total_equipos,
            "total_telemetria": total_telemetria,
            "total_alertas": total_alertas,
            "alertas_activas": alertas_activas
        }
    }