from pwdlib import PasswordHash
from pwdlib.exceptions import HashVerificationError, UnknownHashError

from datetime import timezone, datetime, timedelta
from typing import Any

import jwt

from app.core.config import get_settings

settings = get_settings()

password_hash = PasswordHash.recommended()

def hash_password(plain_password:str)->str:
    hashed_password = password_hash.hash(plain_password)

    return hashed_password

def verify_password(plain_password:str,hashed_password:str)->bool:
    try:
        return password_hash.verify(plain_password,hashed_password)
    except (HashVerificationError,UnknownHashError):
        return False

def create_access_token(subject:str)->str:

    now = datetime.now(timezone.utc)

    expires_at = now + timedelta(
        minutes=settings.access_token_expire_minutes
    ) 

    payload = {
        "sub":subject,
        "iat":int(now.timestamp()),
        "exp":int(expires_at.timestamp()),
    }

    access_token =  jwt.encode(
        payload,
        settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm,
    )

    return access_token


def decode_access_token(token:str) -> dict[str, Any]:
    payload = jwt.decode(
        token,
        settings.jwt_secret_key,
        algorithms=[settings.jwt_algorithm],
        options={
            "require": ["sub", "iat", "exp"]
        }
    )

    return payload

