from fastapi import APIRouter, HTTPException
from app.database import db
from bson import ObjectId

router = APIRouter()

def alerta_serializer(alerta) -> dict:
    return {
        "id": str(alerta["_id"]),
        "equipo_id": alerta["equipo_id"],
        "tipo": alerta["tipo"],
        "valor": alerta["valor"],
        "mensaje": alerta["mensaje"],
        "activa": alerta["activa"],
        "creada_en": alerta.get("creada_en")
    }

@router.get("/alertas")
async def listar_alertas():
    alertas = []
    async for a in db.alertas.find():
        alertas.append(alerta_serializer(a))
    return alertas

@router.get("/alertas/activas")
async def alertas_activas():
    alertas = []
    async for a in db.alertas.find({"activa": True}):
        alertas.append(alerta_serializer(a))
    return alertas

@router.put("/alertas/{id}/resolver")
async def resolver_alerta(id: str):
    resultado = await db.alertas.update_one(
        {"_id": ObjectId(id)},
        {"$set": {"activa": False}}
    )
    if resultado.matched_count == 0:
        raise HTTPException(status_code=404, detail="Alerta no encontrada")
    return {"mensaje": "Alerta resuelta correctamente"}