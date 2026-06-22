import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_api_analyze_success():
    """Тест: успешный POST запрос с валидным JSON"""
    payload = {"text": "Отличный качественный свитер!"}
    response = client.post("/analyze", json=payload)
    
    assert response.status_code == 200
    data = response.json()
    assert "sentiment" in data
    assert "confidence" in data
    assert data["review_text"] == payload["text"]

def test_api_analyze_invalid_json():
    """Тест: отправка некорректного JSON. должна вернуть 422"""
    payload = "Просто голый текст без структуры"
    response = client.post("/analyze", json=payload)
    
    assert response.status_code == 422

def test_api_analyze_empty_text():
    """Тест: отправка пустого текста должна вызвать ошибку 400 Bad Request"""
    payload = {"text": "   "}
    response = client.post("/analyze", json=payload)
    
    assert response.status_code == 400
    assert response.json()["detail"] == "Текст отзыва не может быть пустым"