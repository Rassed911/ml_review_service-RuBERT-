# 📊 End-to-End ML Review Service (NLP & MLOps)

Продакшен-реди сервис автоматического анализа тональности отзывов для маркетплейсов с использованием глубокого обучения, микросервисной архитектуры и практик MLOps.

## 🛠 Технологический стек
* **ML Core:** PyTorch, Hugging Face Transformers (RuBERT)
* **Backend:** FastAPI, Uvicorn, Pydantic v2
* **Database:** MySQL, SQLAlchemy (ORM)
* **MLOps / Infrastructure:** Docker, Docker Compose, MLflow (Tracking Server)
* **QA / Testing:** Pytest, HTTPX
* **Frontend:** Streamlit

## 📐 Архитектура проекта
1. **FastAPI (Backend):** Принимает отзывы, использует PyTorch модель для инференса в режиме Singleton (модель загружается в память один раз).
2. **MySQL (Storage):** Сохраняет историю всех запросов, предсказания и уровень уверенности модели (`confidence`).
3. **MLflow (Research):** Изолированный скрипт валидации оценивает качество моделей на контрольной выборке и трекает метрики (Accuracy/Duration).
4. **Streamlit (UI):** Бизнес-дашборд, который визуализирует статистику напрямую из MySQL в реальном времени.

## 🚀 Быстрый запуск (Локально)

### 1. Клонирование и настройка окружения
```bash
git clone https://github.com/Rassed911/ml_review_service-RuBERT-
cd ml_review_service
pip install -r requirements.txt
```

### 2. Запуск инфраструктуры в Docker
Поднимите контейнеры MySQL и MLflow Tracking Server в фоновом режиме:
```bash
docker-compose up -d
```

### 3. Запуск бэкенда (FastAPI)
```bash
python -m uvicorn app.main:app --reload
```
*Swagger-документация будет доступна по адресу: `http://localhost:8000/docs`*

### 4. Запуск дашборда (Streamlit)
```bash
python -m streamlit run ui.py
```
*Интерфейс откроется на: `http://localhost:8501`*

## 🧪 Тестирование
Проект полностью покрыт модульными и интеграционными тестами. Для запуска тестов выполните:
```bash
python -m pytest
```