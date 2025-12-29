from pydantic import BaseModel

class UsuarioDTO(BaseModel):
    nome:str
    email:str
    senha:str
    telefone:str