#Этот код описывает схемы Pydantic (DTO — Data Transfer Object), 
#которые используются в FastAPI для валидации входящих данных от пользователя и форматирования исходящих ответов сервера.

from pydantic import BaseModel

class ReviewInput(BaseModel):
    text: str

class AnalysisOutput(BaseModel):
    review_text: str # возвращаемый текст отзыва
    sentiment: str # вычисленная тональность (positive, negative, neutral)
    confidence: int #уверенность ML-модели в процентах.
#class Config: с параметром from_attributes = True .Критически важная настройка: она позволяет Pydantic автоматически читать данные напрямую из ORM-моделей 
# SQLAlchemy (объектов классов), а не только из стандартных словарей Python (dict). 
# Благодаря этому FastAPI сможет взять объект базы данных ReviewAnalysis и напрямую преобразовать его в JSON-ответ по схеме AnalysisOutput.
    class Config:
        from_attributes = True