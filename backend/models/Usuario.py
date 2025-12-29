from pydantic import BaseModel
from typing import Optional
class Usuario(BaseModel):
    id:Optional[str] = None
    nome:Optional[str] = None
    email:Optional[str] = None
    senha:Optional[str] = None
    telefone:Optional[str] = None
    tipo_usuario:Optional[str] = None
    