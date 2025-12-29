import jwt
from datetime import datetime,timedelta
from fastapi import HTTPException
#pip install PyJWT
class TokenService():
        
    SECRET_KEY = "SGUYSDSIJSDISDGFRARTYUIKJ"
    @staticmethod
    def criar_token(id_usuario,id_tipo_usuario):
        payload = {
            "id" : id_usuario,
            "id_tipo_usuario": id_tipo_usuario,
            "exp": datetime.utcnow() + timedelta(hours = 2)
        }
        token = jwt.encode(payload, TokenService.SECRET_KEY,algorithm = "HS256")
        return token
    @staticmethod
    def validar_token(token:str):
        try:
            decoded = jwt.decode(token, TokenService.SECRET_KEY, algorithms=["HS256"])
            return decoded
        except jwt.ExpiredSignatureError:
            raise HTTPException(status_code=403, detail="Token expirado")
        except jwt.InvalidTokenError:
            raise HTTPException(status_code=403, detail="Token inválido")


