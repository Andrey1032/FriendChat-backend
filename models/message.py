from sqlalchemy import Column, Integer, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from ..database import Base
from datetime import datetime


class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(Text, nullable=False)
    time = Column(DateTime, default=datetime.utcnow, nullable=False)
    id_chat = Column(Integer, ForeignKey('chats.id'), nullable=False)
    id_user = Column(Integer, ForeignKey('users.id'), nullable=False)

    def __repr__(self):
        return f'<Chat(id={self.id}, user_1="{self.id_user_1}", user_2="{self.id_user_2}")>'
