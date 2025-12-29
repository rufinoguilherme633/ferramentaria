from pydantic import BaseModel
from datetime import datetime

class SolicitacaoAprovarDTO(BaseModel):
    data_entrega: datetime
