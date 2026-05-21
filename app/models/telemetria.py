from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class Telemetria(BaseModel):
    equipo_id: str
    cpu_porcentaje: float
    ram_porcentaje: float
    disco_porcentaje: float
    temperatura: Optional[float] = None
    timestamp: Optional[datetime] = None