
from fastapi import APIRouter
from service.FerramentaService import FerramentaService
from fastapi import Header
from typing import Optional
from fastapi.requests import Request
from fastapi.responses import RedirectResponse
from dto.FerramentaUpdateDTO import FerramentaUpdateDTO
from fastapi import  UploadFile, File, Form
from fastapi import HTTPException
from fastapi import HTTPException

router = APIRouter(prefix = "/ferramentas", tags=["Ferramentas"])



@router.get("/")
def pegar_todas_ferramentas():
    return  FerramentaService.pegar_todas_ferramentas()

@router.post("/")
def criar_ferramenta(
    nome: str = Form(...),
    descricao: str = Form(...),
    foto: UploadFile = File(...),
    quantidade: int = Form(...)):
    
    try:
        return FerramentaService.criar_ferramenta(nome, descricao, foto, quantidade)
    except Exception as e:
        return {"error": str(e)}

@router.get("/{id_ferramenta}")
def pegar_pelo_id(id_ferramenta:int):
    data = FerramentaService.pegar_pelo_id(id_ferramenta)
    if data is None :
        raise HTTPException(status_code=404, detail="Nenhuma ferramenta encontrada")
    return data

@router.put("/{id_ferramenta}")
def atualizar_ferramenta(
    id_ferramenta: str,
    nome: str = Form(...),
    descricao: str = Form(...),
    quantidade: int = Form(...),
    foto: Optional[UploadFile] = File(None),
    authorization: Optional[str] = Header(default=None)
):
    if not authorization:
        raise HTTPException(status_code=401, detail="Não autorizado")

    token = authorization.replace("Bearer ", "")

    ferramenta_data = {
        "nome": nome,
        "descricao": descricao,
        "quantidade": quantidade,
        "foto": foto  # UploadFile ou None
    }

    return FerramentaService.atualizar_ferramenta(token, id_ferramenta, ferramenta_data)


@router.delete("/{id_ferramenta}")
def deletar_ferramenta(id_ferramenta:int, authorization:Optional[str] = Header(default=None)):
    
    print(authorization)
    if not authorization:
        raise HTTPException(status_code=401, detail="Not logged in")

    token = authorization.replace("Bearer ","")
  
    return FerramentaService.deletar_ferramenta(id_ferramenta,token)



@router.get("/saber_mais/{id_ferramenta}")
def saber_mais(id_ferramenta, request:Request, Authorization: Optional[str] = Header(default=None)):
        

    print(f"authentication ${Authorization}")
    if not Authorization:
        return {"error": "Usuário não autenticado"}

    ferramenta = FerramentaService.pegar_pelo_id(id_ferramenta)
    print(ferramenta)
    if ferramenta:
       ## return template.TemplateResponse("emprestimo.html",context={"request":request,"ferramenta":ferramenta})
        return ferramenta
    else:
        return {"message": "nenhuma Ferramenta Encontrada"}





   