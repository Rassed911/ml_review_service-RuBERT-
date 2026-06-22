import pytest
from ml_core.model import model_service

def test_model_positive_prediction():
    """Тест: модель должна распознать явно позитивный отзыв"""
    text = "Это самый лучший товар, очень быстро доставили, рекомендую!"
    sentiment, confidence = model_service.predict(text)
    
    assert sentiment == "positive"
    assert 0 <= confidence <= 100

def test_model_negative_prediction():
    """Тест: модель должна распознать явно негативный отзыв"""
    text = "Ужасный сервис, все сломалось в первый же день. Полный отстой."
    sentiment, confidence = model_service.predict(text)
    
    assert sentiment == "negative"
    assert 0 <= confidence <= 100

def test_model_empty_text_handling():
    """Тест: модель должна вернуть дефолтный лейбл на пустую строку без падения"""
    sentiment, confidence = model_service.predict("")
    assert sentiment in ["neutral", "positive", "negative"]