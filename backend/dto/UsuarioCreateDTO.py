
from pydantic import BaseModel

class UsuarioCreateDTO(BaseModel):
    nome:str
    email:str
    senha:str
    telefone:str
    tipo_usuario:int
