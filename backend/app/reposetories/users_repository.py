from sqlalchemy.orm import Session
from typing import Optional, List

from ..models import User
from ..schemas import UserCreate, UserResponse

class UsersRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_by_id(self, user_id: int) -> Optional[User]:
        return self.session.query(User).filter(User.id == user_id).first()

    def create(self, user: UserCreate) -> User:
        db_user = User(**user.model_dump())
        self.session.add(db_user)
        self.session.commit()
        self.session.refresh(db_user)

        return db_user