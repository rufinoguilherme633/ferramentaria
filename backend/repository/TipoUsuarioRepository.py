from bd import transformar_tupla_em_json, conectar

class TipoUsuarioRepository:

    def tipo_usuario_id(cursor, id:int):
        

                cursor.execute("select * from tipo_usuario where id = ?",(id))
                result = cursor.fetchone()
                descricao = cursor.description
                return result, descricao


