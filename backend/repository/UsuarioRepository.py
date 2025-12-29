from bd import transformar_tupla_em_json, conectar

from dto.UsuarioDTO import UsuarioDTO
from dto.UsuarioCreateDTO import UsuarioCreateDTO
from fastapi import HTTPException

class UsuarioRepository:

    def pegar_todos_usuario(cursor):
 
        cursor.execute("select id,nome from usuarios where tipo_usuario not in(3)")
        usuarios = cursor.fetchall()
        description = cursor.description
        return usuarios, description


    def pegar_pelo_id(cursor ,id_usuario:int):

        cursor.execute("select * from usuarios where id = ?",(id_usuario))
        usuario = cursor.fetchone()
        description = cursor.description
        return usuario,description
        
 
    def login(cursor, email:str, senha:str):
        cursor.execute( "SELECT * FROM usuarios WHERE email = ? AND senha = ?",(email, senha))
        result = cursor.fetchone()
        descricao = cursor.description
        return result, descricao



    def atualizar_usuario(cursor, usuario: UsuarioDTO, id_usuario):

                cursor.execute(
                    """
                    UPDATE usuarios
                    SET nome = ?, email = ?, senha = ?, telefone = ?
                    WHERE id = ?
                    """,
                    (usuario.nome, usuario.email, usuario.senha, usuario.telefone, id_usuario))
            
                rowcount =  cursor.rowcount
                return rowcount
 



    def deletar_usuario(cursor, id):
        cursor.execute(
            """
            delete from  usuarios
            WHERE id = ?
            """,
            (id)
        )

        rowcount =  cursor.rowcount
        return rowcount

    def criar_usuario(novo_usuario:UsuarioCreateDTO):
        cursor.execute(
            """
            insert into usuarios(nome, email, senha, telefone, tipo_usuario) values(?,?,?,?,?)
            """
            (novo_usuario.nome, novo_usuario.email, novo_usuario.senha, novo_usuario.telefone, novo_usuario.tipo_usuario)
        )

