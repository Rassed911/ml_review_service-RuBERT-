#Управление конфигурацией и настройка подключения к базе данных Mysql

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MYSQL_USER: str = "root"
    MYSQL_PASSWORD: str = "secret"
    MYSQL_HOST: str = "localhost"
    MYSQL_PORT: int = 3306
    MYSQL_DB: str = "ml_reviews"


#def database_url(self) -> str: — метод динамически собирает и возвращает готовую строку подключения (URL) к базе данных MySQL через драйвер pymysql. 
#Она склеивает все параметры в формат: mysql+pymysql://root:secret@localhost:3306/ml_reviews
    @property # @property — декоратор, который превращает метод database_url в свойство. К нему можно обращаться как к обычной переменной (без круглых скобок ()).
    def database_url(self) -> str:
        return f"mysql+pymysql://{self.MYSQL_USER}:{self.MYSQL_PASSWORD}@{self.MYSQL_HOST}:{self.MYSQL_PORT}/{self.MYSQL_DB}"

settings = Settings()