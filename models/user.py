from sqlalchemy import Column, String, Integer, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from ..database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    login = Column(String(100), unique=True, index=True)
    password = Column(String(255), nullable=False)
    name = Column(String(100), nullable=False)
    surname = Column(String(100), nullable=False)
    patronymic = Column(String(100), nullable=True)
    registration_date = Column(
        DateTime, default=datetime.utcnow, nullable=False)

    chats = relationship("Chat", back_populates='user')
    messages = relationship("Message", back_populates='user')

    def __repr__(self):
        return f'<User(id={self.id}, login="{self.login}>")'
