from sqlalchemy.orm import Session
from passlib.context import CryptContext

from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate
from app.models.user import User


pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")


class AuthService:
    def __init__(self, db: Session):
        self.user_repo = UserRepository(db)

    def hash_password(self, password: str) -> str:
        return pwd_context.hash(password)

    def create_user(self, user_data: UserCreate) -> User:
        existing_user = self.user_repo.get_by_email(user_data.email)

        if existing_user:
            raise ValueError("Email already registered")

        password_hash = self.hash_password(user_data.password)

        return self.user_repo.create(
            email=user_data.email,
            password_hash=password_hash,
            full_name=user_data.full_name
        )

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        return pwd_context.verify(plain_password, hashed_password)