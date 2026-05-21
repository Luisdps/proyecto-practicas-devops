from fastapi import APIRouter, HTTPException
from app.database import db
from app.models.telemetria import Telemetria
from bson import ObjectId
from datetime import datetime

router = APIRouter()

UMBRAL_CPU = 80.0
UMBRAL_RAM = 85.0
UMBRAL_DISCO = 90.0

async def generar_alerta(equipo_id: str, tipo: str, valor: float):
    alerta = {
        "equipo_id": equipo_id,
        "tipo": tipo,
        "valor": valor,
        "mensaje": f"⚠️ {tipo} al {valor}% supera el umbral permitido",
        "activa": True,
        "creada_en": datetime.utcnow()
    }
    await db.alertas.insert_one(alerta)

@router.post("/telemetria")
async def recibir_telemetria(datos: Telemetria):
    equipo = await db.equipos.find_one({"_id": ObjectId(datos.equipo_id)})
    if not equipo:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")

    registro = datos.dict()
    registro["timestamp"] = datetime.utcnow()
    await db.telemetria.insert_one(registro)

    if datos.cpu_porcentaje > UMBRAL_CPU:
        await generar_alerta(datos.equipo_id, "CPU", datos.cpu_porcentaje)
    if datos.ram_porcentaje > UMBRAL_RAM:
        await generar_alerta(datos.equipo_id, "RAM", datos.ram_porcentaje)
    if datos.disco_porcentaje > UMBRAL_DISCO:
        await generar_alerta(datos.equipo_id, "DISCO", datos.disco_porcentaje)

    return {
        "mensaje": "Telemetría registrada correctamente",
        "equipo_id": datos.equipo_id,
        "cpu_porcentaje": datos.cpu_porcentaje,
        "ram_porcentaje": datos.ram_porcentaje,
        "disco_porcentaje": datos.disco_porcentaje,
        "timestamp": registro["timestamp"].isoformat()
    }