from fastapi import APIRouter, HTTPException
from app.database import db
from app.models.equipo import EquipoCreate, EquipoUpdate
from bson import ObjectId
from datetime import datetime

router = APIRouter()

def equipo_serializer(equipo) -> dict:
    return {
        "id": str(equipo["_id"]),
        "nombre": equipo["nombre"],
        "tipo": equipo["tipo"],
        "sistema_operativo": equipo.get("sistema_operativo"),
        "ip": equipo.get("ip"),
        "cliente_id": equipo["cliente_id"],
        "creado_en": equipo.get("creado_en")
    }

@router.post("/equipos")
async def crear_equipo(equipo: EquipoCreate):
    cliente = await db.clientes.find_one({"_id": ObjectId(equipo.cliente_id)})
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    nuevo = equipo.dict()
    nuevo["creado_en"] = datetime.utcnow()
    resultado = await db.equipos.insert_one(nuevo)
    creado = await db.equipos.find_one({"_id": resultado.inserted_id})
    return equipo_serializer(creado)

@router.get("/equipos")
async def listar_equipos():
    equipos = []
    async for e in db.equipos.find():
        equipos.append(equipo_serializer(e))
    return equipos

@router.get("/clientes/{id}/equipos")
async def equipos_de_cliente(id: str):
    equipos = []
    async for e in db.equipos.find({"cliente_id": id}):
        equipos.append(equipo_serializer(e))
    return equipos

@router.put("/equipos/{id}")
async def actualizar_equipo(id: str, equipo: EquipoUpdate):
    datos = {k: v for k, v in equipo.dict().items() if v is not None}
    await db.equipos.update_one({"_id": ObjectId(id)}, {"$set": datos})
    actualizado = await db.equipos.find_one({"_id": ObjectId(id)})
    if not actualizado:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")
    return equipo_serializer(actualizado)

@router.delete("/equipos/{id}")
async def eliminar_equipo(id: str):
    resultado = await db.equipos.delete_one({"_id": ObjectId(id)})
    if resultado.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")
    return {"mensaje": "Equipo eliminado correctamente"}