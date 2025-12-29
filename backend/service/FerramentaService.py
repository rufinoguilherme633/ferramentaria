from bd import pegar_dados
from models import Ferramenta
from repository.FerramentaRepository import FerramentaRepository
from dto.FerramentaUpdateDTO import FerramentaUpdateDTO
from bd import transformar_tupla_em_json, conectar
from fastapi import  UploadFile, File, Form
import os
from service.TokenService import TokenService
from repository.SolicitacaoRepository import SolicitacaoRepository

import qrcode
from fastapi import HTTPException

from repository.UsuarioRepository import UsuarioRepository

class FerramentaService:
    @staticmethod
    def pegar_todas_ferramentas():
        conn = conectar()
        if conn is None:
            print("Erro: não foi possível conectar ao banco de dados.")
            raise HTTPException(status_code=500, detail="Erro na conexão com o banco de dados.")
        try:

            with conn.cursor() as cursor:
                ferramentas, description = FerramentaRepository.pegar_todas_ferramentas(cursor)
                dados_json = transformar_tupla_em_json(ferramentas, description, lista=True)
                return dados_json
        except Exception as error:
            print(f'Erro ao pegar ferramentas: {error}')
            raise HTTPException(status_code=500, detail="Erro ao buscar ferramentas no banco de dados.")
        finally:
            conn.close()

    @staticmethod
    def pegar_pelo_id(id_ferramenta:int):
    
        
        conn = conectar()
    
        try:

            with conn.cursor() as cursor:
                ferramenta,description = FerramentaRepository.pegar_pelo_id(cursor, id_ferramenta)
                if not ferramenta:
                    return None
                dados_json =  transformar_tupla_em_json(ferramenta,description,lista =False)
                return dados_json
        finally:
            conn.close()



    ##OBS : faltar o post de criar
    @staticmethod
    def atualizar_ferramenta(token: str, id_ferramenta: str, ferramenta: dict):
        decoded = TokenService.validar_token(token)
        pasta_fotos = "/var/www/ferramentaria/frontend/assets/ferramentas"
        os.makedirs(pasta_fotos, exist_ok=True)

        nova_foto = ferramenta.get("foto")  # Pode ser UploadFile ou None

        if ferramenta["quantidade"] < 0:
             raise HTTPException(status_code = 400, detail = "nao pode ser valor abaixo de 0");
        conn = conectar()

        try:
            with conn.cursor() as cursor:
                usuario_adm, desc_usuario_adm = UsuarioRepository.pegar_pelo_id(cursor, int(decoded["id"]))
                if not usuario_adm:
                    raise HTTPException(status_code=404, detail="Usuario não encontrado")
                if int(decoded["id_tipo_usuario"]) != 3:
                    raise HTTPException(status_code=403, detail="Usuario não tem permissão para essa requisicao")

                # 🔹 Busca a ferramenta atual no banco
                ferramenta_atual, description = FerramentaRepository.pegar_pelo_id(cursor, id_ferramenta)
                if not ferramenta_atual:
                    return {"erro": "Ferramenta não encontrada"}

                ferramenta_atual_dict = transformar_tupla_em_json(ferramenta_atual,description,lista =False)

                if nova_foto and hasattr(nova_foto, "file"):
                    caminho_foto_completo = os.path.join(pasta_fotos, nova_foto.filename)
                    caminho_foto_relativo = f"assets/ferramentas/{nova_foto.filename}"

                    nova_foto.file.seek(0)
                    with open(caminho_foto_completo, "wb") as f:
                        f.write(nova_foto.file.read())

                    ferramenta["foto"] = caminho_foto_relativo
                else:
                    # 🔹 Caso contrário, mantém a imagem antiga
                    ferramenta["foto"] = ferramenta_atual_dict["foto"]

                if  ferramenta["quantidade"] < ferramenta_atual_dict["quantidade"]:
#                    nova_quantidade = ferramenta_atual_dict["quantidade"] -ferramenta["quantidade"]
#                    nova_quantidade_disponivel = ferramenta_atual_dict["quantidade_disponiveis"] - nova_quantidade
#                    rowcount_ferramenta = FerramentaRepository.atualizar_quantidade_ferramenta(
#                        cursor, ferramenta_atual_dict["id"],  nova_quantidade_disponivel
#                    )
#                    print(f"aqui ${nova_quantidade}" )
#                    if rowcount_ferramenta <= 0:
#                        conn.rollback()
#                        raise HTTPException(status_code=404, detail= "Falha ao atualizar quantidade da ferramenta")
#                    conn.commit()
                     ferramentas_nao_devolvidas, description  = SolicitacaoRepository.ferramentas_nao_devolvidas(cursor)
                     solicitacao_response,description  =SolicitacaoRepository.solicitacao_nao_aprovadas(cursor)
                     if ferramentas_nao_devolvidas or  solicitacao_response:
                         raise HTTPException(status_code=404, detail= "valide se ha solicitacoes pendentes")

                # 🔹 Agora atualiza no banco com SQL simples
                rowcount = FerramentaRepository.atualizar_ferramenta(cursor, ferramenta, id_ferramenta)

                if rowcount == 0:
                    raise HTTPException(status_code=404, detail=  "Nada foi atualizado")
                
                if  ferramenta["quantidade"] > ferramenta_atual_dict["quantidade"]:
                    if  ferramenta_atual_dict["quantidade_disponiveis"] > 0:
                        nova_quantidade = ferramenta["quantidade"] - ferramenta_atual_dict["quantidade"]
                        nova_quantidade_disponivel = ferramenta_atual_dict["quantidade_disponiveis"] + nova_quantidade 
                        rowcount_ferramenta = FerramentaRepository.atualizar_quantidade_ferramenta(
                            cursor, ferramenta_atual_dict["id"],  nova_quantidade_disponivel
                        )
                        print(f"aqui ${nova_quantidade}" )
                        if rowcount_ferramenta <= 0:
                            conn.rollback()
                            raise HTTPException(status_code=404, detail= "Falha ao atualizar quantidade da ferramenta")
                conn.commit()


                return {"message": "Atualizado com sucesso"}

        except Exception as e:
            conn.rollback()
            print(f"Erro: {e}")
            raise HTTPException(status_code=500, detail= str(e))
        finally:
            conn.close()

        
        

    @staticmethod
    def deletar_ferramenta(id_ferramenta,token):
        decoded = TokenService.validar_token(token)
        conn = conectar()
        try:
            with conn.cursor() as cursor:

                usuario, desc_usuario = UsuarioRepository.pegar_pelo_id(cursor, decoded["id"])
                if not usuario:
                    raise HTTPException(status_code=404, detail="Usuario não encontrado")
                usuario_json = transformar_tupla_em_json(usuario, desc_usuario, lista=False)

                ferramenta, desc_ferramenta = FerramentaRepository.pegar_pelo_id(cursor, id_ferramenta)
                if not ferramenta:
                     raise HTTPException(status_code=404, detail="Ferramenta não encontrado")
                ferramenta_json = transformar_tupla_em_json(ferramenta, desc_ferramenta, lista=False)
                rowcount = FerramentaRepository.deletar_ferramenta(cursor,id_ferramenta)
                
                conn.commit()

                if rowcount == 0:
                    return {"erro": "ferramenta não encontrada"}
                
                return {"message": "deletado com sucesso"}


        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail= str(error))

        finally:
            conn.close()





    @staticmethod
    def criar_ferramenta(
        nome: str = Form(...),
        descricao: str = Form(...),
        foto: UploadFile = File(...),
        quantidade: int = Form(...)
    ):
        conn = conectar()
        ## url_base = "http://10.50.1.103:8000/emprestimo_ferramenta"
        url_base = "https://australia.cxcontact.com.br//emprestimo_ferramenta"
        pasta_fotos = "/var/www/ferramentaria/frontend/assets/ferramentas"
        pasta_qrcode = "/var/www/ferramentaria/frontend/assets/qrcode"
        os.makedirs(pasta_fotos, exist_ok=True)
        os.makedirs(pasta_qrcode, exist_ok=True)

        caminho_foto_completo = os.path.join(pasta_fotos, foto.filename)
        caminho_foto_relativo = f"assets/ferramentas/{foto.filename}"

        # salvar foto
        foto.file.seek(0)
        with open(caminho_foto_completo, "wb") as f:
            f.write(foto.file.read())

        try:
            cursor = conn.cursor()

            # Inserir ferramenta e já retornar o id
            cursor.execute("""
                INSERT INTO ferramentas (nome, descricao, foto, quantidade, quantidade_disponiveis, qrcode)
                OUTPUT INSERTED.id
                VALUES (?, ?, ?, ?, ?, ?)
            """, (nome, descricao, caminho_foto_relativo, quantidade, quantidade, ""))
            last_id = cursor.fetchone()[0]
            print(f"Aqui o last_id: {last_id}")

            # gerar QR code com link para a ferramenta
            url_ferramenta = f"{url_base}/{last_id}"
            img = qrcode.make(url_ferramenta)
            nome_qrcode = f"{last_id}.png"
            caminho_qrcode_completo = os.path.join(pasta_qrcode, nome_qrcode)
            img.save(caminho_qrcode_completo)
            caminho_qrcode_relativo = f"assets/qrcode/{nome_qrcode}"

            # atualizar o registro com o QR code gerado
            cursor.execute("""
                UPDATE ferramentas
                SET qrcode = ?
                WHERE id = ?
            """, (caminho_qrcode_relativo, last_id))
            conn.commit()
            cursor.close()

            return {
                "message": "Ferramenta criada com sucesso",
                "id": last_id,
                "qrcode": caminho_qrcode_relativo
            }

        finally:
            conn.close()
