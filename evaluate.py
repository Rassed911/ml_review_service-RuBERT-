import mlflow
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from sklearn.metrics import accuracy_score, classification_report

# 1. Указываем MLflow, куда отправлять логи (наш контейнер)
mlflow.set_tracking_uri("http://localhost:5000")
mlflow.set_experiment("Review_Sentiment_Evaluation")

# 2. Наш тестовый датасет (проверочная выборка)
test_data = [
    {"text": "Отличный товар, рекомендую всем!", "true_label": "positive"},
    {"text": "Ужасное качество, не покупайте этот хлам.", "true_label": "negative"},
    {"text": "Обычный свитер, ничего особенного.", "true_label": "neutral"},
    {"text": "Не советую, разочарован покупкой", "true_label": "negative"}, 
    {"text": "Доставка быстрая, но коробка помята.", "true_label": "neutral"},
]

def run_evaluation(model_name: str, run_name: str):
    with mlflow.start_run(run_name=run_name): #открывает новую сессию логирования в MLflow.
        # Логируем параметры модели в MLflow
        mlflow.log_param("model_name", model_name) #сохраняет в админку MLflow метаданные: какую именно модель мы сейчас тестируем.
        
        # Загружаем модель PyTorch  код загружает токенизатор и модель, переводит её в режим eval() и под дебагом @torch.no_grad() делает предсказания 
        # для каждого отзыва из датасета.
    
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForSequenceClassification.from_pretrained(model_name)
        model.eval()
        
        predictions = []
        true_labels = [item["true_label"] for item in test_data]
        
        # Инференс PyTorch
        for item in test_data:
            inputs = tokenizer(item["text"], return_tensors="pt", truncation=True, max_length=512)
            with torch.no_grad():
                outputs = model(**inputs)
            
            # Маппинг для модели (адаптируйте под конкретную модель)
            # Для простоты примера сделаем базовый логический маппинг по id2label.(например, joy, sad) переводятся в стандартные positive, negative или neutral.
            pred_idx = torch.argmax(outputs.logits, dim=-1).item()
            raw_label = model.config.id2label[pred_idx].lower()
            
            # Универсальный маппинг для обеих моделей
            if "pos" in raw_label or "joy" in raw_label or "like" in raw_label:
                predictions.append("positive")
            elif "neg" in raw_label or "sad" in raw_label or "ang" in raw_label or "dislike" in raw_label:
                predictions.append("negative")
            else:
                predictions.append("neutral")
                
        # Считаем бизнес-метрику Accuracy (точность) .вычисляет общую точность модели (процент правильно угаданных тональностей).
        acc = accuracy_score(true_labels, predictions)
        
        # Логируем метрики в MLflow
        mlflow.log_metric("accuracy", acc) #отправляет полученную точность в интерфейс MLflow для сравнения
        
        print(f"Эксперимент {run_name} завершен. Accuracy: {acc}")

if __name__ == "__main__":
    # Локальная модель — базовый запуск
    run_evaluation(
        model_name="seara/rubert-tiny2-russian-emotion-detection-cedr", 
        run_name="baseline_run"
    )
    
    # Имитируем «улучшенную» модель (запустим её же, назвав по-другому)
    # Она гарантированно подгрузится из вашего локального кэша без интернета
    run_evaluation(
        model_name="seara/rubert-tiny2-russian-emotion-detection-cedr", 
        run_name="experiment_v2_optimized"
    )