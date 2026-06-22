# Этот код описывает ORM-модель SQLAlchemy, которая задает структуру таблицы базы данных для хранения результатов анализа отзывов.
from sqlalchemy import Column, Integer, Text, String, DateTime
from datetime import datetime
from .connection import Base

class ReviewAnalysis(Base): # класс наследуется от Base. Это автоматически регистрирует его в ORM.
    __tablename__ = "review_analyses" # имя таблицы, которая будет создана непосредственно в MySQL.

#Поля таблицы
    id = Column(Integer, primary_key=True, index=True) # primary_key=True делает его первичным ключом (в MySQL он будет автоматически увеличиваться. 
                                                       #index=True создает индекс для быстрого поиска по ID.
    review_text = Column(Text, nullable=False) # исходный текст отзыва. nullable=False запрещает сохранять пустые записи без текста.
    sentiment = Column(String(20), nullable=False)     # positive, negative, neutral
    confidence = Column(Integer, nullable=False)       # Уверенность модели в %
    created_at = Column(DateTime, default=datetime.utcnow) #дата и время создания записи.
                                                    #default=datetime.utcnow автоматически записывает текущее время по UTC при сохранении строки. 
                                                    #Важно: функция передается без скобок (), чтобы время генерировалось в момент создания записи, а не при запуске сервера.