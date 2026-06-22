#Этот код настраивает подключение к базе данных через SQLAlchemy и создает генератор сессий для веб-фреймворка FastAPI.

from sqlalchemy import create_engine #создания "движка" подключения. Он управляет пулом соединений (Connection Pool) с MySQL.

#sessionmaker: фабрика для создания сессий. Сессия — это конкретное "окно" или транзакция для работы с данными.
# declarative_base: базовый класс для ORM-моделей. От него наследуются классы Python, которые будут представлять таблицы в БД.
from sqlalchemy.orm import sessionmaker, declarative_base
from config.config import settings # импорт объекта настроек из config.py 

engine = create_engine(settings.database_url, pool_pre_ping=True) #Принимает строку подключения. Параметр pool_pre_ping=True проверяет, "живо" ли соединение с MySQL перед каждым запросом.
#Создает кастомный класс сессии, привязанный к нашему движку (bind=engine).autocommit=False: запрещает автоматическое сохранение изменений. Вам нужно явно писать db.commit(), 
# чтобы подтвердить транзакцию.Это защищает от случайной порчи данных.autoflush=False: отключает автоматический сброс изменений в БД перед выполнением каждого запроса query.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base() # Инициализирует реестр моделей. Все ваши будущие таблицы (например, class User(Base):) будут регистрироваться здесь.
 
# Наш контекстный менеджер для работы с БД в FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()