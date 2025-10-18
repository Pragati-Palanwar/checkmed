from fastapi import Header, HTTPException
from .config import settings

def verify_token(x_api_token: str = Header(...)):
    if x_api_token != settings.API_TOKEN:
        raise HTTPException(status_code=401, detail='Invalid or missing token')
    return True
