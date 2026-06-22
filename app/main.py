#Этот код объединяет все созданные ранее модули в единое рабочее приложение FastAPI. Он создает главный веб-сервер и описывает один POST-маршрут для анализа отзывов

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database.connection import get_db, engine
from database.models import Base, ReviewAnalysis
from ml_core.model import model_service
from app.schemas import ReviewInput, AnalysisOutput

app = FastAPI(title="ML Review End-to-End Service")

# Автоматически создаем таблицы в MySQL при старте (для MVP этого достаточно)
Base.metadata.create_all(bind=engine)
#=============================================
#         Объявление эндпоинта 
#=============================================
#Создает маршрут, который принимает HTTP-запросы методом POST по адресу /analyze.
#response_model=AnalysisOutput указывает FastAPI автоматически отформатировать возвращаемый результат в JSON строго по схеме ответа. 
# Благодаря настройке from_attributes = True в Pydantic, сервер сможет корректно прочитать ORM-объект из базы данных.
@app.post("/analyze", response_model=AnalysisOutput)
#=============================================
#       Аргументы функции и валидация
#=============================================
def analyze_review(payload: ReviewInput, db: Session = Depends(get_db)): #payload: ReviewInput: FastAPI ожидает тело запроса в формате JSON. 
    #                                                       Текст автоматически валидируется (проверяется, что это строка) и помещается в объект payload.
    #                                                    #db: Session = Depends(get_db): механизм внедрения зависимостей (Dependency Injection). 
    #                                                    #Перед выполнением функции FastAPI вызывает get_db(), открывает сессию связи с MySQL и передает её в переменную db.
    #Проверка не пустая ли строка пришла на вход:
    if not payload.text.strip():
        raise HTTPException(status_code=400, detail="Текст отзыва не может быть пустым")
#=============================================
#           Основная логика
#=============================================
    # 1. Прогон через PyTorch модель - Анализ текста. На выходе мы получаем кортеж со значениями sentiment (например, 'positive') и confidence (уверенность в %).
    sentiment, confidence = model_service.predict(payload.text)

    # 2. Сохранение лога в базу данных MySQL
    db_record = ReviewAnalysis(
        review_text=payload.text,
        sentiment=sentiment,
        confidence=confidence
    )
    db.add(db_record) # подготавливает объект к сохранению в сессии.
    db.commit() #фиксирует транзакцию — данные физически записываются в таблицу MySQL.
    db.refresh(db_record) #обновляет объект данными из базы данных (чтобы получить автоматически сгенерированные поля, такие как id и created_at).

    # 3. Возврат ответа пользователю.Функция возвращает ORM-объект db_record. FastAPI трансформирует его в JSON согласно AnalysisOutput и отправляет клиенту.
    return db_record