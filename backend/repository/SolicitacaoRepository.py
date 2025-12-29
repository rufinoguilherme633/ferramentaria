from bd import transformar_tupla_em_json, conectar
from dto.SolicitacaoInsertDTO import SolicitacaoInsertDTO
from dto.SolicitacaoAprovarDevolucao import SolicitacaoAprovarDevolucao

from datetime import datetime

class SolicitacaoRepository:

    def pegar_pelo_id(cursor ,solicitacao_id:int):

        cursor.execute("select * from solicitacao where id = ?",(solicitacao_id))
        solicitacao = cursor.fetchone()
        description = cursor.description
        return solicitacao,description

    def administrador_solicitar_para_usuario(cursor,solicitacao):
        cursor.execute("""
            INSERT INTO solicitacao (
                id_usuario_solicitante,
                id_ferramenta,
                status_solicitacao,
                status_entrega,
                id_usuario_aprovador,
                data_solicitacao,
                data_entrega,
                data_devolucao
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            solicitacao['id_usuario_solicitante'],
            solicitacao["id_ferramenta"],
            solicitacao['status_solicitacao'],
            solicitacao['status_entrega'],
            solicitacao['id_usuario_aprovador'],
            solicitacao['data_solicitacao'],
            solicitacao['data_entrega'],
            solicitacao['data_devolucao']
        ))
        return cursor.rowcount

    


    def usuario_solicitar(cursor, solicitacao):
        cursor.execute("""
            INSERT INTO solicitacao (
                id_usuario_solicitante,
                id_ferramenta,
                status_solicitacao,
                status_entrega,
                id_usuario_aprovador,
                data_solicitacao,
                data_entrega,
                data_devolucao
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            solicitacao['id_usuario_solicitante'],
            solicitacao["id_ferramenta"],
            solicitacao['status_solicitacao'],
            solicitacao['status_entrega'],
            solicitacao['id_usuario_aprovador'],
            solicitacao['data_solicitacao'],
            solicitacao['data_entrega'],
            solicitacao['data_devolucao']
        ))
        return cursor.rowcount


    def ferramentas_nao_devolvidas(cursor):
        cursor.execute('''
            SELECT 
            solicitacao.id,
            solicitante.nome AS solicitante,
            ferramentas.nome,
            data_entrega, 
            data_solicitacao,
            aprovador.nome AS aprovador,
            data_devolucao
            FROM solicitacao
            INNER JOIN usuarios AS solicitante
                ON solicitante.id = solicitacao.id_usuario_solicitante
            INNER JOIN ferramentas
                ON ferramentas.id = solicitacao.id_ferramenta
            INNER JOIN usuarios AS aprovador
                ON aprovador.id = solicitacao.id_usuario_aprovador
            WHERE solicitacao.data_devolucao IS NULL
            AND status_entrega != 5;
        ''')
        ferramenta = cursor.fetchall()
        description = cursor.description
        return ferramenta, description

    
    def solicitacao_nao_aprovadas(cursor):
        cursor.execute('''
            SELECT 
            solicitacao.id,
            solicitante.nome AS solicitante,
            ferramentas.nome,
            data_entrega, 
            data_solicitacao,
            
            data_devolucao
            FROM solicitacao
            INNER JOIN usuarios AS solicitante
                ON solicitante.id = solicitacao.id_usuario_solicitante
            INNER JOIN ferramentas
                ON ferramentas.id = solicitacao.id_ferramenta
            WHERE solicitacao.data_devolucao IS NULL
            AND status_solicitacao = 1 and status_entrega is  NULL;
        ''')
        ferramenta = cursor.fetchall()
        description = cursor.description
        return ferramenta, description

    def aprovar_devolucao(cursor, solicitacao:SolicitacaoAprovarDevolucao):
        cursor.execute("update solicitacao set status_entrega = 5,  data_devolucao = ? where id = ? ", (solicitacao.data_devolucao, solicitacao.id_solicitacao))
        rowcount =  cursor.rowcount
        return rowcount

    def aprovar_solicitacao(cursor, id_solicitacao, data_entrega, id_usuario_aprovador):
        cursor.execute(
            """
            UPDATE solicitacao 
            SET status_solicitacao = 2,
                status_entrega = 4,
                id_usuario_aprovador = ?,
                data_entrega = ?
            WHERE id = ?
            """,
            (id_usuario_aprovador, data_entrega, id_solicitacao)
        )
        rowcount =  cursor.rowcount
        return rowcount


