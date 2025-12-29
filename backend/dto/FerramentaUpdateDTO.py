from pydantic import BaseModel
from typing import Optional
class FerramentaUpdateDTO(BaseModel):
    nome: str 
    descricao: str 
    foto: Optional[str] = None
    quantidade: int