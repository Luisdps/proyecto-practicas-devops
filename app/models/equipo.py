from pydantic import BaseModel
from typing import Optional

class EquipoCreate(BaseModel):
    nombre: str
    tipo: str
    sistema_operativo: Optional[str] = None
    ip: Optional[str] = None
    cliente_id: str

class EquipoUpdate(BaseModel):
    nombre: Optional[str] = None
    tipo: Optional[str] = None
    sistema_operativo: Optional[str] = None
    ip: Optional[str] = None