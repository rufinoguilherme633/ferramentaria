from bd import pegar_dados
from repository.UsuarioRepository import UsuarioRepository
from dto.LoginDTO import LoginDTO
from dto.UsuarioDTO import UsuarioDTO
from repository.TipoUsuarioRepository import TipoUsuarioRepository
from bd import transformar_tupla_em_json, conectar
from service.TokenService import  TokenService
class UsuarioService:
    @staticmethod
    def pegar_todos_usuario():
        conn = conectar()

        try:
            with conn.cursor() as cursor:
                usuarios,description = UsuarioRepository.pegar_todos_usuario(cursor)
                dados_json =  transformar_tupla_em_json(usuarios,description,lista =True)
                return dados_json
        except Exception as error:
            print(f'error ${error}')
        finally:
            conn.close()

    @staticmethod
    def pegar_pelo_id(id_ferramenta:int):
        conn = conectar()
        try:
            with conn.cursor() as cursor:
                usuario,description = UsuarioRepository.pegar_pelo_id(cursor,id_ferramenta)
                if not usuario:
                    return {"erro": "usuario não encontrada"}
               
                dados_json =  transformar_tupla_em_json(usuario,description,lista =False)
                return dados_json
        except Exception as error:
            print(f'error ${error}')
        finally:
            conn.close()

        


    ##OBS : faltar o post de criar
    
    @staticmethod
    def login(email:str, senha:str):
        conn = conectar() 
        try:
            with conn.cursor() as cursor:
                usuario, description = UsuarioRepository.login(cursor,email,senha) 
                if not usuario:
                    return None  # login inválido  
                dados_json =  transformar_tupla_em_json(usuario,description,lista =False)
                tipo_usuario,description_tipo_usuario = TipoUsuarioRepository.tipo_usuario_id(cursor,dados_json["tipo_usuario"])
                    
                dados_json_tipo_usuario =  transformar_tupla_em_json(tipo_usuario,description_tipo_usuario,lista =False)
                # data = {
                #     "token": dados_json["id"],
                #     "tipo_usuario": dados_json_tipo_usuario["nome"]
                # }
                token = TokenService.criar_token(dados_json["id"],dados_json_tipo_usuario["id"])
                data = {
                    "token": token,
                    "tipo_usuario": dados_json_tipo_usuario["nome"],
                }
                return data   
                
        finally:
            conn.close()




    @staticmethod
    def atualizar_usuario(usuario:UsuarioDTO, id_usuario: int):
        conn = conectar()

        try:
            with conn.cursor() as cursor:
                rowcount = UsuarioRepository.atualizar_usuario(cursor, usuario, id_usuario)
                if rowcount == 0:
                    return {"erro": "não encontrado"}
                conn.commit()
                return {"message": "atualizado com sucesso"}

        except Exception as error:
            conn.rollback()
            print(f'error {error}')
            return {"erro": str(error)}

        finally:
            conn.close()




    @staticmethod
    def deletar_usuario(id_usuario: int):
        conn = conectar()

        try:
            with conn.cursor() as cursor:
                rowcount =UsuarioRepository.deletar_usuario(cursor,id_usuario)

                if rowcount == 0:
                    return {"erro": "não encontrado"}
                conn.commit()
                return {"message": "deletado com sucesso"}

        except Exception as error:
            print(f'error {error}')
            return {"erro": str(error)}

        finally:
            conn.close()
            
    @staticmethod
    def criar_usuario(usuario):
        
        return None
