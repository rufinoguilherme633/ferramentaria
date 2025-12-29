
from fastapi import APIRouter
from service.SolicitacaoService import SolicitacaoService
from fastapi import Header
from dto.SolicitacaoAdministradorParaUsuarioDTO import SolicitacaoAdministradorParaUsuarioDTO
from dto.SolicitacaoUsuarioDTO import SolicitacaoUsuarioDTO

from dto.SolicitacaoAprovarDTO import SolicitacaoAprovarDTO

from fastapi import Header
from typing import Optional
from dto.SolicitacaoAprovarDevolucao import SolicitacaoAprovarDevolucao
from fastapi import HTTPException
router = APIRouter(prefix = "/solicitacao", tags=["Ferramentas"])

@router.post("/")
def administrador_solicitar_para_usuario(solicitacao: SolicitacaoAdministradorParaUsuarioDTO, Authorization:Optional[str] = Header(default=None)):
    
    if not Authorization:
        raise HTTPException(status_code=401, detail="Not logged in")

    token = Authorization.replace("Bearer ","")
    print("token "+ token)
    return  SolicitacaoService.administrador_solicitar_para_usuario(solicitacao,token)



@router.post("/usuario")
def usuario_solicitar(solicitacao: SolicitacaoUsuarioDTO, Authorization:Optional[str] = Header(default=None)):
    print(f'ferramentaantes oi ${solicitacao}')
    print("oi")
    if not Authorization:
        raise HTTPException(status_code=401, detail="Not logged in")

    token = Authorization.replace("Bearer ","")
    print("token "+ token)
    return  SolicitacaoService.usuario_solicitar(solicitacao,token)
    
@router.get("/ferramentas_nao_devolvidas")  
def ferramentas_nao_devolvidas(Authorization:Optional[str] = Header(default=None)):
    if not Authorization:
        raise HTTPException(status_code= 401,detail="Não logado")
    token = Authorization.replace("Bearer ","")
    print(f"aqui - > {token}")
    print("token "+ token)
    return  SolicitacaoService.ferramentas_nao_devolvidas(token)



@router.post("/aprovar_devolucao")  
def aprovar_devolucao(solicitacao:SolicitacaoAprovarDevolucao, Authorization:Optional[str] = Header(default=None)):
    if not Authorization:
        raise HTTPException(status_code=401, detail="Not logged in")

    token = Authorization.replace("Bearer ","")
    print("token "+ token)
    return  SolicitacaoService.aprovar_devolucao(solicitacao,token)



@router.post("/aprovar_solicitacao/{id_solicitacao}")  
def aprovar_solicitacao(id_solicitacao, dados: SolicitacaoAprovarDTO, Authorization:Optional[str] = Header(default=None)):

    if not Authorization:
        raise HTTPException(status_code=401, detail="Not logged in")

    token = Authorization.replace("Bearer ","")
    print("token "+ token)
    return  SolicitacaoService.aprovar_solicitacao(id_solicitacao, dados.data_entrega, token)



@router.get("/ferramentas_nao_aprovadas")  
def solicitacao_nao_aprovadas(Authorization:Optional[str] = Header(default=None)):
    if not Authorization:
        return {"error":"não logado"}
    token = Authorization.replace("Bearer ","")
    print("token "+ token)
    return  SolicitacaoService.solicitacao_nao_aprovadas(token)
    

