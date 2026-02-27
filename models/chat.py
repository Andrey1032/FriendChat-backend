from sqlalchemy import Column, Integer,ForeignKey
from sqlalchemy.orm import relationship
from ..database import Base


class Chat(Base):
    __tablename__ = "chats"

    id = Column(Integer, primary_key=True, index=True)
    id_user_1 = Column(Integer, ForeignKey('users.id'), nullable=False)
    id_user_2 = Column(Integer, ForeignKey('users.id'), nullable=False)

    messages = relationship("Message", back_populates='uchatsr')

    def __repr__(self):
        return f'<Chat(id={self.id}, user_1={self.id_user_1}, user_2={self.id_user_2})>'
