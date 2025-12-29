import pyodbc
from typing import Optional

dados_conexao = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=10.20.1.41,1433;"
    "DATABASE=ferramentaria;"
    "UID=sa;"
    "PWD=cxcontact@2020;"
    "TrustServerCertificate=yes;"
)
    
        
def conectar():
    try:
        print("conexao bem sucesso") 
        conexao = pyodbc.connect(dados_conexao) 
        return conexao
    except Exception as error:
        print(f'erro na conexao ${error}')
        return None
  

def pegar_dados(sql, params:Optional[tuple] = None, fetchone = False): 
    conn = conectar()
    if conn is None:
        return {"message": "Erro na conexão com o banco de dados."}
    
    try:
        with conn.cursor() as cursor:

            if params:
                cursor.execute(sql,params)
            else:
                cursor.execute(sql)
            
            if fetchone:
                results = cursor.fetchone()
                if results:
                    dados_json =  transformar_tupla_em_json(results,cursor.description,False)
                    return dados_json
                else: 
                    return {"message":"nenhum dado encontrado"} 
            else:
                results = cursor.fetchall()
                if results:
                    dados_json =  transformar_tupla_em_json(results,cursor.description,True)
                    return dados_json
                else: 
                    return {"message":"nenhum dado encontrado"} 
    

    except Exception as error:
        return {'error': str(error)}
    finally:
        conn.close()




def transformar_tupla_em_json(tupla, tuple_description, lista:bool = False):  
    chaves = [chaves[0] for  chaves in tuple_description]
    results = []

    if lista:
        for valores in tupla:
            results.append(dict(zip(chaves,valores)))
        return results
    else:
        return dict(zip(chaves,tupla))





