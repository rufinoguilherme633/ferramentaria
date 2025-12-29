from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class SolicitacaoAprovarDevolucao(BaseModel):
    id_solicitacao: int
    data_devolucao: datetime
