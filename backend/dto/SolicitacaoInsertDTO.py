from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class SolicitacaoInsertDTO(BaseModel):
    id_usuario_solicitante: int
    id_ferramenta: int
    status_solicitacao: int
    status_entrega: Optional[int] = None
    id_usuario_aprovador: Optional[int] = None
    data_solicitacao: datetime
    data_entrega: Optional[datetime] = None
    data_devolucao: Optional[datetime] = None
