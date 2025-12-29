from pydantic import BaseModel
from datetime import datetime

class SolicitacaoAdministradorParaUsuarioDTO(BaseModel):
    id_usuario_solicitante:int
    id_ferramenta:int
    data_solicitacao:datetime
    data_entrega:datetime