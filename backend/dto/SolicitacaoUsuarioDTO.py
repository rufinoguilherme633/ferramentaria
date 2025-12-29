from pydantic import BaseModel
from datetime import datetime

class SolicitacaoUsuarioDTO(BaseModel):
    id_ferramenta:int
    data_solicitacao:datetime
