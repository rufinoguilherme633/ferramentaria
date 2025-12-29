from fastapi import FastAPI
from pydantic import BaseModel
from uuid import uuid4
from bd import conectar
from bd import pegar_dados
from fastapi.middleware.cors import CORSMiddleware
from fastapi.requests import Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi import Header
import qrcode
import os 
from datetime import datetime
from typing import Optional

# from service.FerramentaService import trazer_ferramenta as service_trazer_ferramenta
# from service.FerramentaService import trazer_todas_ferramentas as service_trazer_ferramenta


from models.Usuario import Usuario
from models.Solicitacao import Solicitacao


# from repository.FerramentaRepository import  FerramentaRepository

from controller.FerramentaController import router as ferramenta_router
from controller.UsuarioController import router as usuario_router
from controller.SolicitacaoController import router as solicitacao_router

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods = ["*"],
    allow_headers=["*"]
)


app.include_router(ferramenta_router)
app.include_router(usuario_router)
app.include_router(solicitacao_router)


#app.mount("/static", StaticFiles( directory="C:\\projetos\\ferramentaria\\frontend"))

class FerramentaModel(BaseModel):
    nome: str
    descricao: str
    foto: str
    qrcode: str
    quantidade: int


class FerramentaPostarModelDTO(BaseModel):
    nome: str
    descricao: str
    foto: str
    quantidade: int



class Ferramenta(BaseModel):
    id: int
    nome: str
    descricao: str
    foto: str
    qrcode: str
    quantidade: int


class SolicitacaoPendente(BaseModel):
    solicitacao:int
    solicitante:str
    ferramentas:str
    data_entrega:datetime
    data_solicitacao:datetime
    aprovador:str




#template = Jinja2Templates(
#    directory= "C:\\Users\\guilherme\\Downloads\\Ferramentas\\pages"
#)


#BASE_URL ="http:// 10.50.1.105:8000"






# @app.get("/emprestimo_ferramenta/{id_ferramenta}")
# def emprestimo_ferramenta(id_ferramenta, request:Request, authentication: Optional[str] = Header(default=None)):
        




# @app.post("/ferramentas")
# def criar_ferramenta(ferramenta:FerramentaPostarModelDTO):

    
#     conn = conectar()
    
#     url = f'{BASE_URL}/emprestimo_ferramenta'
#     caminho_completo_salvar_imagem = "C:/Users/guilherme/Downloads/Ferramentas/assets/qrcode/"
#     os.makedirs(caminho_completo_salvar_imagem, exist_ok = True)
#     try:
#         with conn.cursor() as cursor:

#             cursor.execute("INSERT INTO ferramentas (nome, descricao, foto, quantidade) VALUES (%s,%s,%s,%s)",(
#                 ferramenta.nome,ferramenta.descricao,ferramenta.foto, ferramenta.quantidade
#             ))
#             conn.commit()
#             last_id = cursor.lastrowid
#             qrcode_like_salvo = url + "/"+str(cursor.lastrowid)
#             img = qrcode.make(qrcode_like_salvo)
#             nome = str(cursor.lastrowid) +".png"
#             caminho_completo = os.path.join(caminho_completo_salvar_imagem , nome)
#             img.save(caminho_completo)

#             caminho_relativo = f"assets/qrcode/{nome}"

#             cursor.execute("update ferramentas set qrcode = %s where id = %s ",(caminho_relativo,last_id))
            
#             conn.commit()
#             return {"message":"ferramenta criada com sucesso"}
#     finally:
#         conn.close()


# @app.put("/ferramentas/{id_ferramenta}")
# def atualizar_ferramenta(id_ferramenta:str, ferramenta:FerramentaModel):
#     conn=conectar()
#     ferramenta:Ferramenta
#     try:
#             with conn.cursor() as cursor:
                
               
#                     cursor.execute("update ferramentas set nome =%s, descricao =%s, foto =%s, qrcode =%s, quantidade =%s where id = %s",
#                             (ferramenta.nome,ferramenta.descricao,ferramenta.foto, ferramenta.qrcode, ferramenta.quantidade, id_ferramenta))
                    
#                     conn.commit()

#                     if cursor.rowcount == 0:
#                         return {"erro":"não encontrado"}


#                     return {"message":"atualizado com suceeso"}          
             
#     except Exception as e:
#         return {"erro":str(e)}
#     finally:
#         conn.close()



# @app.get("/emprestimo_ferramenta/{id_ferramenta}")
# def emprestimo_ferramenta(id_ferramenta, request:Request, authentication: Optional[str] = Header(default=None)):
        


#     #if not authentication:
#      #   return RedirectResponse(url="http://192.168.18.9:5500/pages/login.html")  
#     #token = authentication.replace("Bearer ","")
#     conn= conectar()
#     ferramenta:FerramentaModel
#     try:
#         with conn.cursor() as cursor:
#             cursor.execute("select * from ferramentas where id = %s",(id_ferramenta))
#             ferramenta = cursor.fetchone()

#             return template.TemplateResponse(
#         "emprestimo.html",
#             context={"request":request,"ferramenta":ferramenta}
#     )
#     finally:
#         conn.close()
  



## melhoria (pegar quem entregou) 

# @app.post("/emprestimo_ferramenta/solicitar")
# def solicitar(solicitacao_request: Solicitacao, Authorization:Optional[str] = Header(default=None)):
#     print(solicitacao_request)
#     conn = conectar()
#     token = Authorization.replace("Bearer ","")
#     print("token "+token)
#     try:
#        with  conn.cursor() as cursor:
#         cursor.execute("select * from usuarios where id = %s",(int(solicitacao_request.id_usuario_solicitante)))
#         usuario = cursor.fetchone()
#         print(usuario)
#         if usuario:
#                 cursor.execute("select * from ferramentas where id = %s",(int(solicitacao_request.id_ferramenta)))
#                 ferramenta = cursor.fetchone()
#                 print(ferramenta)
#                 if ferramenta:
#                     solicitacao = {
#                         "id_usuario_solicitante": int(usuario["id"]) ,
#                         "id_ferramenta" : int(ferramenta["id"]),
#                         "status_solicitacao":  2,
#                         "status_entrega" :  4,
#                         "id_usuario_aprovador" : int(token),
#                         "data_solicitacao" :  solicitacao_request.data_solicitacao,
#                         "data_entrega" :  solicitacao_request.data_solicitacao,
#                         "data_devolucao" : None,
#                     }
#                     cursor.execute("INSERT INTO solicitacao ( id_usuario_solicitante,id_ferramenta, status_solicitacao,status_entrega,id_usuario_aprovador,data_solicitacao,data_entrega,data_devolucao) VALUES(%s,%s,%s,%s,%s,%s,%s,%s)",(
#                         solicitacao["id_usuario_solicitante"],
#                         solicitacao["id_ferramenta"],
#                         solicitacao["status_solicitacao"],
#                         solicitacao["status_entrega"],
#                         solicitacao["id_usuario_aprovador"],
#                         solicitacao["data_solicitacao"],
#                         solicitacao["data_entrega"],
#                         solicitacao["data_devolucao"] 
#                 ))
#                     conn.commit()
#                     return  {"message":"criado com sucesso"}
        
#                 else:
#                     return {"400":"nenhum ferramenta encontrada"}
#         else:
#             return {"400":"nenhum usuario encontrado"}
#     except Exception as error:
#              return {"error":"erro %s" +  str(error)}
#     finally:
#         conn.close()



# @app.get("/solicitacao/nao_devolvidas")
# def listar_nao_devolvidas():
#     print("cai aqui")
#     conn =conectar()
    
#     try:
#         with conn.cursor() as cursor:
            
#             cursor.execute("""select 
#                                 solicitacao.id,
#                                 solicitante.nome AS solicitante,
#                                 ferramentas.nome
#                                 data_entrega , 
#                                 data_solicitacao,
#                                 aprovador.nome as aprovador
#                             from solicitacao 
#                                 inner join 
#                                     usuarios as solicitante on
#                                         solicitante.id  = solicitacao.id_usuario_solicitante 
#                                 inner join 
#                                     ferramentas as ferramentas on
#                                     ferramentas.id = solicitacao.id_ferramenta
#                                 inner join 
#                                     usuarios as aprovador on
#                             aprovador.id  = solicitacao.id_usuario_aprovador where  solicitacao.data_devolucao is null and status_entrega != 5
#             """)
            
#             ferramenta = cursor.fetchone()
#             if ferramenta:
#                 return ferramenta
#             else: 
#                 return{"error":"usuario encontrado"}
#     finally:
#         conn.close()
  




# @app.post("/login")
# def login(login: Usuario):
#     try:
#         usuario = pegar_dados(
#             "select * from usuarios where email = ? and senha = ?",
#             (Usuario.email, Usuario.senha),
#             fetchone=True
#         )
#         print(usuario)

#         if "message" in usuario:
            
#             return {"error": "Usuário ou senha incorretos"}

        
#         return {"token": usuario["id"]}

#     except Exception as error:
#         return {"error": str(error)}


    


##@app.put("/usuario/atualizar")
##def atualizar():



##ADM poderá criar os usuario
# @app.post("/usuario")
# def criar_usuario(usuario:Usuario, authorization: Optional[str] =  Header(default=None)):
   
#     ##print(authorization)
#     if not authorization:
#         return {"message":"naõ autenticado"}
#         ##RedirectResponse(url="http://192.168.18.9:5500/pages/login.html") 
    
#     token = authorization.replace("Bearer ","")

#     conn = conectar()

#     try:
#         with conn.cursor() as cursor:

#             cursor.execute("select * from usuarios where id = %s",(int(token)))
#             if cursor.rowcount > 0:
#                 response_usuario = cursor.fetchone()

#                 id_tipo_usuario = int(response_usuario["tipo_usuario"])
#                 print(id_tipo_usuario)
#                 if id_tipo_usuario != 3:
#                     return {"message": "não autorizado, você precisa ser administrado"}
#                 else:
#                     cursor.execute("INSERT INTO usuarios (nome, email, senha, telefone, tipo_usuario) values(%s,%s,%s,%s,%s)",(
#                         usuario.nome,
#                         usuario.email,
#                         usuario.senha,
#                         usuario.telefone,
#                         usuario.tipo_usuario
#                     ))

#                     conn.commit()
#                     return {"message":"usuario cadastrado com sucesso"}
#             else:
#                 return {"message":"Nenhum usuario encontrado"}
           
#     finally:
#         conn.close()




# @app.delete("/usuario/{id_usuario}")
# def deletar_usuario(id_usuario: int, authorization: Optional[str] = Header(default=None)):

#     if not authorization:
#         return {"message":"não autenticado"}
    
#     token = authorization.replace("Bearer ","")

#     conn = conectar()

#     try:
#          with conn.cursor() as cursor:

#              cursor.execute("select * from usuarios where id =%s",(int(token)))

#              if cursor.rowcount > 0:
#                  usuario = cursor.fetchone()
#                  id_tipo_usuario = int(usuario["tipo_usuario"])
#                  print(id_tipo_usuario)
#                  if id_tipo_usuario != 3:
#                     return {"message":"você não tem altorizacao"}
                 
#                  cursor.execute("select * from  usuarios where id =%s",int(id_usuario))
#                  if cursor.rowcount > 0:
#                         cursor.execute("delete from usuarios where id = %s", int(id_usuario))
#                         conn.commit()
#                         return {"message":"excluido com sucesso"}
#                  else:
#                         return {"error":"nenhum usuario encontrado"}
#              else:
                 
#                  return {"error":"nenhum usuario encontrado"}
#     finally:
#         conn.close()



# @app.get("/usuario/lista_usuarios")
# def  pegar_lista_usuarios():
    
#     lista_usuarios = pegar_dados("select * from usuarios",fetchone=False)
#     return lista_usuarios

    











