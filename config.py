'''
    Описание приложения и настройки
'''

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str  = 'FriendChatAPI'
    debug: bool = True
    database_url: str = 'sqlite:/// ./friend-chat.db'
    cors_origins: list = [
        "http://localhost:5173",
        "http://localhost:3000",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000",
    ]
    static_dir: str = "static"
    files_dir: str = "static/files"
    
    class Config:
        env_file = ".env"

settings = Settings()
    