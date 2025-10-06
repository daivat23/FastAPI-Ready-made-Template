from passlib.context import CryptContext
from datetime import datetime, timedelta, timezone
from jose import jwt
from app.core.config import settings


# Use pbkdf2_sha256 instead of bcrypt to avoid the 72-byte limit issue
pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")


def _prepare_password(password: str) -> str:
    """
    Prepare password for hashing.
    pbkdf2_sha256 doesn't have length restrictions, so we can return the password as-is.
    """
    return password


def get_password_hash(password: str) -> str:
    safe_password = _prepare_password(password)
    return pwd_context.hash(safe_password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    safe_password = _prepare_password(plain_password)
    return pwd_context.verify(safe_password, hashed_password)


def create_access_token(data: dict, expires_delta: timedelta = None) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (
        expires_delta
        or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    to_encode.update({"exp": expire})
    return jwt.encode(
        to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM
    )
