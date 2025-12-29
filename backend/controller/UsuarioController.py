
from fastapi import APIRouter
from service.UsuarioService import UsuarioService
from dto.LoginDTO import LoginDTO
from dto.UsuarioDTO import UsuarioDTO
from fastapi import HTTPException
router = APIRouter(prefix = "/usuario", tags=["Usuario"])

@router.get("/lista_usuarios")
def pegar_todos_usuario():
    return  UsuarioService.pegar_todos_usuario()


@router.get("/{id_usuario}")
def pegar_pelo_id(id_usuario:int):
    return UsuarioService.pegar_pelo_id(id_usuario)

@router.post("/login")
def login(login:LoginDTO):
   
    data =UsuarioService.login(login.email, login.senha)
    if data is None :
        raise HTTPException(status_code=401, detail="Usuário ou senha inválidos")
    return data

@router.put("/{id_usuario}")
def atualizar_usuario(usuario: UsuarioDTO, id_usuario):
    return UsuarioService.atualizar_usuario(usuario, id_usuario)

 ## POST inserir

@router.delete("/{id}")
def deletar_usuarioa(id:int):
    return UsuarioService.deletar_usuario(id)
   