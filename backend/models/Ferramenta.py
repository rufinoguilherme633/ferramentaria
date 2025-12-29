from pydantic import BaseModel
from datetime import datetime
from typing import Optional



class Ferramenta(BaseModel):
    id:Optional[int] = None
    nome: Optional[str] = None
    descricao: Optional[str] = None
    foto: Optional[str] = None
    qrcode: Optional[str] = None
    quantidade:Optional[str] = None