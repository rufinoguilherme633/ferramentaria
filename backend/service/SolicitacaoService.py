from bd import transformar_tupla_em_json, conectar
from repository.SolicitacaoRepository import SolicitacaoRepository
from repository.UsuarioRepository import UsuarioRepository
from repository.FerramentaRepository import FerramentaRepository
from dto.SolicitacaoAdministradorParaUsuarioDTO import SolicitacaoAdministradorParaUsuarioDTO
from dto.SolicitacaoUsuarioDTO import SolicitacaoUsuarioDTO
from dto.SolicitacaoInsertDTO import SolicitacaoInsertDTO
from dto.SolicitacaoAprovarDevolucao import SolicitacaoAprovarDevolucao
from datetime import datetime
from service.TokenService import TokenService
from fastapi import HTTPException
class SolicitacaoService:
    
    @staticmethod
    def administrador_solicitar_para_usuario(solicitacao: SolicitacaoAdministradorParaUsuarioDTO, token):
        decoded = TokenService.validar_token(token)
        conn = conectar()
        try:
            with  conn.cursor() as cursor:
        
                usuario_adm, desc_usuario_adm = UsuarioRepository.pegar_pelo_id(cursor, decoded["id"])
                if not usuario_adm:
                     raise HTTPException(status_code=404, detail="Usuario não encontrado")

                if decoded["id_tipo_usuario"] != 3:
                     raise HTTPException(status_code=403, detail="usuario não tem permissão para solicitar")

                usuario, desc_usuario = UsuarioRepository.pegar_pelo_id(cursor, solicitacao.id_usuario_solicitante)
                if not usuario:
                    raise HTTPException(status_code=404, detail="Usuario não encontrado")
                usuario_json = transformar_tupla_em_json(usuario, desc_usuario, lista=False)

            
                ferramenta, desc_ferramenta = FerramentaRepository.pegar_pelo_id(cursor, solicitacao.id_ferramenta)
                if not ferramenta:
                     raise HTTPException(status_code=404, detail="Ferramenta não encontrado")
                ferramenta_json = transformar_tupla_em_json(ferramenta, desc_ferramenta, lista=False)
                if ferramenta_json["quantidade_disponiveis"] <= 0:
                        raise HTTPException(status_code=400, detail ="Não há ferramentas disponíveis para solicitação")
                        
                dados_solicitacao = {
                        "id_usuario_solicitante": usuario_json["id"],
                        "id_ferramenta": int(ferramenta_json["id"]),
                        "status_solicitacao": 2,
                        "status_entrega": 4,
                        "id_usuario_aprovador":decoded["id"] ,
                        "data_solicitacao": solicitacao.data_solicitacao,
                        "data_entrega": solicitacao.data_entrega,
                        "data_devolucao": None
                    }

                solicitacao_response = SolicitacaoRepository.usuario_solicitar(cursor, dados_solicitacao)

                nova_quantidade = ferramenta_json["quantidade_disponiveis"] - 1
                rowcount_ferramenta = FerramentaRepository.atualizar_quantidade_ferramenta(
                    cursor, ferramenta_json["id"], nova_quantidade
                )
                print(f"aqui ${nova_quantidade}" )
                if rowcount_ferramenta <= 0:
                    conn.rollback()
                    raise HTTPException(status_code=404, detail= "Falha ao atualizar quantidade da ferramenta")
                conn.commit()
                return {"message": "Solicitação criada com sucesso"}                 

        except  HTTPException as e:
            raise e
        except Exception as error:
            print(f'error {error}')
            conn.rollback()
            raise HTTPException(status_code=500, detail=str(error))
        finally:
            conn.close()


    @staticmethod
    def usuario_solicitar(solicitacao: SolicitacaoUsuarioDTO, token):
        decoded = TokenService.validar_token(token)
        conn = conectar() 
        try:
            with  conn.cursor() as cursor:
                usuario, desc_usuario = UsuarioRepository.pegar_pelo_id(cursor, decoded["id"])
                if not usuario:
                    raise HTTPException(status_code=404, detail="Usuario não encontrado")
                usuario_json = transformar_tupla_em_json(usuario, desc_usuario, lista=False)

                ferramenta, desc_ferramenta = FerramentaRepository.pegar_pelo_id(cursor, solicitacao.id_ferramenta)
                if not ferramenta:
                     raise HTTPException(status_code=404, detail="Ferramenta não encontrado")
                ferramenta_json = transformar_tupla_em_json(ferramenta, desc_ferramenta, lista=False)
                
                if ferramenta_json["quantidade_disponiveis"] <= 0:
                    raise HTTPException(status_code=400, detail ="Não há ferramentas disponíveis para solicitação")
                
                dados_solicitacao = {
                "id_usuario_solicitante": usuario_json["id"],
                "id_ferramenta": int(ferramenta_json["id"]),
                "status_solicitacao": 1,
                "status_entrega": None,
                "id_usuario_aprovador": None,
                "data_solicitacao": solicitacao.data_solicitacao,
                "data_entrega": None,
                "data_devolucao": None
            }
                print(usuario_json["id"])
                solicitacao_response = SolicitacaoRepository.usuario_solicitar(cursor, dados_solicitacao)

                nova_quantidade = ferramenta_json["quantidade_disponiveis"] - 1
                rowcount_ferramenta = FerramentaRepository.atualizar_quantidade_ferramenta(
                    cursor, ferramenta_json["id"], nova_quantidade
                )               
                print(f"aqui ${nova_quantidade}" )
                if rowcount_ferramenta <= 0:
                    conn.rollback()
                    raise HTTPException(status_code=404, detail= "Falha ao atualizar quantidade da ferramenta")
            
                conn.commit()
                return {"message": "Solicitação criada com sucesso"}
        except HTTPException as e:
            
            raise e
        except Exception as error:
            print(f'error {error}')
            conn.rollback()
            raise HTTPException(status_code=500, detail=str(error))
        finally:
            conn.close()



    @staticmethod
    def ferramentas_nao_devolvidas(token):
        decoded = TokenService.validar_token(token)
        conn = conectar() 
        try:
            with  conn.cursor() as cursor:
                usuario_adm, desc_usuario_adm = UsuarioRepository.pegar_pelo_id(cursor, int(decoded["id"]))
                if not usuario_adm:
                    raise HTTPException(status_code=404, detail="Usuario não encontrado")
                print("aqui")

                if int(decoded["id_tipo_usuario"] )!= 3:
                    raise HTTPException(status_code=403, detail="Usuario não tem permissão para essa requisicao")

                ferramentas_nao_devolvidas, description  = SolicitacaoRepository.ferramentas_nao_devolvidas(cursor)
                if not ferramentas_nao_devolvidas:
                    return {"message": "Todas as ferramentas foram devolvidas", "data": []}
                ferramentas_nao_devolvidas_json = transformar_tupla_em_json(ferramentas_nao_devolvidas, description , lista=True)
                return ferramentas_nao_devolvidas_json
                
        except HTTPException as e:
            raise e
        except Exception as error:
            print(f'error {error}')
            conn.rollback()
            raise HTTPException(status_code=500, detail=str(error))
        finally:
            conn.close()



    @staticmethod
    def aprovar_solicitacao(id_solicitacao : int ,data_entrega: datetime ,token):
        decoded = TokenService.validar_token(token)
        conn = conectar() 
        try:
            with  conn.cursor() as cursor:
                usuario_adm, desc_usuario_adm = UsuarioRepository.pegar_pelo_id(cursor, int(decoded["id"]))
                if not usuario_adm:
                    raise HTTPException(status_code=404, detail="Usuario não encontrado")

                if int(decoded["id_tipo_usuario"]) != 3:
                    raise HTTPException(status_code=403, detail="Usuario não tem permissão para essa requisicao")
                solicitacao_response,description  =SolicitacaoRepository.pegar_pelo_id(cursor , id_solicitacao)
                if not solicitacao_response:
                    raise HTTPException(status_code=404, detail="Solicitação não existe")

                rowcount = SolicitacaoRepository.aprovar_solicitacao(cursor, id_solicitacao, data_entrega, int(decoded["id"]) )
                if rowcount == 0:
                    raise HTTPException(status_code=404, detail="Solicitação não existe")
                return {"msg":"Request approved successfully!"}
        except Exception as error:
            print(f'error {error}')
            conn.rollback()
            raise HTTPException(status_code=500, detail=str(error))
        finally:
            conn.close()
        




    @staticmethod
    def aprovar_devolucao(solicitacao:SolicitacaoAprovarDevolucao,token):
        decoded = TokenService.validar_token(token)
        conn = conectar() 
        try:
            with  conn.cursor() as cursor:
                usuario_adm, desc_usuario_adm = UsuarioRepository.pegar_pelo_id(cursor, int(decoded["id"]))
                if not usuario_adm:
                    raise HTTPException(status_code=404, detail="Usuario não encontrado")

                if decoded["id_tipo_usuario"] != 3:
                    raise HTTPException(status_code=403, detail="Usuario não tem permissão para essa requisicao")
                solicitacao_response,description  =SolicitacaoRepository.pegar_pelo_id(cursor , solicitacao.id_solicitacao)
                if not solicitacao_response:
                    raise HTTPException(status_code=404, detail="Solicitação não existe")
                # Transformar solicitação em dicionário
                solicitacao_json = transformar_tupla_em_json(solicitacao_response, description, lista=False)

                ferramenta, desc_ferramenta = FerramentaRepository.pegar_pelo_id(cursor, solicitacao_json["id_ferramenta"])

                if not ferramenta:
                    raise HTTPException(status_code=404, detail="tools not exists")

                ferramenta_json = transformar_tupla_em_json(ferramenta, desc_ferramenta, lista=False)

                rowcount  = SolicitacaoRepository.aprovar_devolucao(cursor,solicitacao)
                if rowcount == 0:
                    return {"erro": "não encontrado"}
                
                nova_quantidade = ferramenta_json["quantidade_disponiveis"] + 1
                if nova_quantidade > ferramenta_json["quantidade"]:
                    return {"message": "Todas as ferramentas foram devolvidas", "data": []}

                rowcount_ferramenta = FerramentaRepository.atualizar_quantidade_ferramenta(
                    cursor, ferramenta_json["id"], nova_quantidade
                )               
                print(f"aqui ${nova_quantidade}" )
                if rowcount_ferramenta <= 0:
                    conn.rollback()
                    raise HTTPException(status_code=500, detail="Falha ao atualizar quantidade da ferramenta")
                conn.commit()

                
                return {"message": "devolucao aprovada com sucesso"}
        except Exception as error:
            print(f'error {error}')
            conn.rollback()
            raise HTTPException(status_code=405, detail= str(error))
        finally:
            conn.close()




    @staticmethod
    def solicitacao_nao_aprovadas(token):
        decoded = TokenService.validar_token(token)
        conn = conectar() 
        try:
            with  conn.cursor() as cursor:
                usuario_adm, desc_usuario_adm = UsuarioRepository.pegar_pelo_id(cursor, decoded["id"])
                if not usuario_adm:
                    raise HTTPException(status_code=404, detail="Usuario não encontrado")

                if decoded["id_tipo_usuario"] != 3:
                    raise HTTPException(status_code=403, detail="Usuario não tem permissão para essa requisicao")
               
                solicitacao_response,description  =SolicitacaoRepository.solicitacao_nao_aprovadas(cursor)
                if not solicitacao_response:
                    return {"message": "Todas as ferramentas foram devolvidas", "data": []}
                dados_json =  transformar_tupla_em_json(solicitacao_response, description ,lista =True)
                
                return dados_json
                
        except Exception as error:       
            print(f'error {error}')
            conn.rollback()
            return {"erro": str(error)}
        finally:
            conn.close()




    @staticmethod
    def minhas_solicitacoes_pendentes():

        try:
            return None
        except Exception as error:
            return None
        finally:
             return None

        
