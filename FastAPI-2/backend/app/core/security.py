from datetime import datetime, timedelta, timezone
import jwt
from pwdlib import PasswordHash

from app.core.config import settings

password_hash = PasswordHash.recommended()

def hash_password(password: str) -> str:
    return password_hash.hash(password)

def verify_password(password: str, hashed_password: str) -> bool:
    return password_hash.verify(password, hashed_password)

def create_tocken(subject: str , tocken_type: str , lifetime: timedelta):
    expire=datetime.now(timezone.utc) + lifetime
    payload={"sub": subject, "type": tocken_type, "exp": expire}
    return jwt.encode(payload, settings.secret_key, algorithm="HS256")

def create_access_token(subject: str)-> str:
    return create_tocken(subject, "access", timedelta(minutes=settings.access_token_expire_minutes))

def create_refresh_token(subject: str)-> str:
    return create_tocken(subject, "refresh", timedelta(days=settings.refresh_token_expire_days))

def decode_token(token: str, expected_type: str) -> str | None:
    try:
        payload=jwt.decode(token, settings.secret_key, algorithms="HS256")
    except jwt.InvalidTokenError:
        return None
    if payload.get("type") != expected_type:
        return None
    return payload.get("sub")