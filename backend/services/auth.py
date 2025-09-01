from passlib.context import CryptContext
from jose import jwt, JWTError, ExpiredSignatureError

from backend.core.settings import settings
from backend.schemas.token import TokenData

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """Return hashed password"""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify password"""
    return pwd_context.verify(plain_password, hashed_password)


def generate_token(token_data: TokenData) -> str:
    """Generate token"""
    return jwt.encode(token_data, settings.SECRET_KEY, algorithm="HS256")


def decode_token(token: str) -> TokenData:
    """Decode token"""
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
        return TokenData(**payload)
    except ExpiredSignatureError:
        raise ValueError("Token expired")
    except JWTError:
        raise ValueError("Invalid token")
