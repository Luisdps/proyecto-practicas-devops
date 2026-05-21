from fastapi import APIRouter, HTTPException
from app.database import db
from app.models.cliente import ClienteCreate, ClienteUpdate
from bson import ObjectId
from datetime import datetime

router = APIRouter()

def cliente_serializer(cliente) -> dict:
    return {
        "id": str(cliente["_id"]),
        "nombre": cliente["nombre"],
        "email": cliente["email"],
        "telefono": cliente.get("telefono"),
        "empresa": cliente.get("empresa"),
        "creado_en": cliente.get("creado_en")
    }

@router.post("/clientes")
async def crear_cliente(cliente: ClienteCreate):
    nuevo = cliente.dict()
    nuevo["creado_en"] = datetime.utcnow()
    resultado = await db.clientes.insert_one(nuevo)
    creado = await db.clientes.find_one({"_id": resultado.inserted_id})
    return cliente_serializer(creado)

@router.get("/clientes")
async def listar_clientes():
    clientes = []
    async for c in db.clientes.find():
        clientes.append(cliente_serializer(c))
    return clientes

@router.put("/clientes/{id}")
async def actualizar_cliente(id: str, cliente: ClienteUpdate):
    datos = {k: v for k, v in cliente.dict().items() if v is not None}
    await db.clientes.update_one({"_id": ObjectId(id)}, {"$set": datos})
    actualizado = await db.clientes.find_one({"_id": ObjectId(id)})
    if not actualizado:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return cliente_serializer(actualizado)

@router.delete("/clientes/{id}")
async def eliminar_cliente(id: str):
    resultado = await db.clientes.delete_one({"_id": ObjectId(id)})
    if resultado.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return {"mensaje": "Cliente eliminado correctamente"}