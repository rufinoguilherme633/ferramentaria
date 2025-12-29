from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class Solicitacao(BaseModel): 
    id: Optional[str] = None
    id_usuario_solicitante: int
    id_ferramenta:int
    status_solicitacao: int
    status_entrega: int
    id_usuario_aprovador: Optional[int] = None
    data_solicitacao: datetime
    data_entrega: Optional[datetime] = None
    data_devolucao: Optional[datetime] = None
