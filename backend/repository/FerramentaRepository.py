from bd import transformar_tupla_em_json, conectar
from dto.FerramentaUpdateDTO import FerramentaUpdateDTO

class FerramentaRepository:

    def pegar_todas_ferramentas(cursor):
        cursor.execute("SELECT * FROM ferramentas")
        ferramentas = cursor.fetchall()
        description = cursor.description
        return ferramentas, description



    def pegar_pelo_id(cursor, id_ferramenta:int):

        cursor.execute("select * from ferramentas where id = ?",(id_ferramenta))
        ferramenta = cursor.fetchone()
        description = cursor.description
        return ferramenta, description


    def atualizar_ferramenta(cursor, ferramenta: dict, id_ferramenta: str):
        cursor.execute(
            """
            UPDATE ferramentas
            SET nome = ?, descricao = ?, foto = ?, quantidade = ?
            WHERE id = ?
            """,
            (
                ferramenta["nome"],
                ferramenta["descricao"],
                ferramenta["foto"],
                ferramenta["quantidade"],
                id_ferramenta
            )
        )
        return cursor.rowcount




    def deletar_ferramenta(cursor, id_ferramenta):
        cursor.execute(
            """
            delete from  ferramentas
            WHERE id = ?
            """,
           (id_ferramenta)
        )
        return cursor.rowcount




    def atualizar_quantidade_ferramenta(cursor, id_ferramenta, quantidade_disponiveis):
        
                cursor.execute(
                    """
                    UPDATE ferramentas
                    SET quantidade_disponiveis = ? 
                    WHERE id = ?
                    """,
                    (quantidade_disponiveis, id_ferramenta)
                )

                rowcount = cursor.rowcount

                return rowcount
                
                

            


    


            

    


            