from jwt import JWT, jwk_from_dict
from jwt.utils import get_int_from_datetime
from datetime import datetime, timedelta
from fastapi import HTTPException

class JWTUtil:
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int
        
    def __init__(self, secret_key: str = "secret-key", algorithm: str = "HS256", access_token_expire_minutes: int = 30):
        self.secret_key = secret_key
        self.algorithm = algorithm
        self.access_token_expire_minutes = access_token_expire_minutes
    
    def create_token(self, email: str) -> tuple:
        expire = datetime.utcnow() + timedelta(minutes=self.access_token_expire_minutes)
        payload = {"sub": email, "exp": get_int_from_datetime(expire)}
        signing_key = jwk_from_dict({"k": self.secret_key, "kty": "oct"})
        token = JWT().encode(payload, signing_key, self.algorithm)
        return token, expire
        
    def verify_token(self, token: str) -> str:
        try:
            signing_key = jwk_from_dict({"k": self.secret_key, "kty": "oct"})
            payload = JWT().decode(token, signing_key, do_time_check=True)
            return payload["sub"]
        except Exception as e:
            raise HTTPException(status_code=401, detail="Invalid or expired token")

