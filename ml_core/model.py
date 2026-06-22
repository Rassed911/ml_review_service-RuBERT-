#Этот код отвечает за ML-часть проекта
#Oн инициализирует предобученную нейросеть (трансформер) и выполняет классификацию тональности текста (Sentiment Analysis) для русского языка.
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

class SentimentClassifier:
    def __init__(self):
        # Используем легковесную и сильную модель для русского языка RuBERT
        self.model_name ="seara/rubert-tiny2-russian-emotion-detection-cedr"
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name) #Загружает токенизатор, который разбивает входной текст (строку) на числа-токены, понятные нейросети.
        self.model = AutoModelForSequenceClassification.from_pretrained(self.model_name)# Загружает саму архитектуру модели с весами для классификации текстов.
        self.model.eval()  # Переводит PyTorch в режим оценки (инференса). Это отключает слои Dropout и батч-нормализацию, обеспечивая стабильные и воспроизводимые предсказания.
        
        # Маппинг выходных лейблов модели на понятные категории
        self.labels = ["neutral", "positive", "negative", "neutral", "neutral", "neutral", "neutral"]

    @torch.no_grad() # Отключаем подсчет градиентов для экономии памяти
    def predict(self, text: str) -> tuple[str, int]:
        #return_tensors="pt" возвращает тензоры PyTorch. truncation=True обрезает текст, если он превышает максимальную длину, которую способна обработать модель.
        inputs = self.tokenizer(text, return_tensors="pt", truncation=True, max_length=512)
        #прогоняет подготовленные токены через нейросеть и возвращает сырые логиты (нелинейные оценки для каждого класса).
        outputs = self.model(**inputs)
        
        # Получаем вероятности через Softmax. Функция Softmax превращает сырые логиты в распределение вероятностей. Сумма всех вероятностей теперь равна 1 (или 100%).
        probabilities = torch.nn.functional.softmax(outputs.logits, dim=-1)
        
        # Находим индекс самого вероятного класса
        prediction_idx = torch.argmax(probabilities, dim=-1).item()
        confidence = int(probabilities[0][prediction_idx].item() * 100)
        
        # Базовый маппинг эмоций модели в стандартный Sentiment
        raw_label = self.model.config.id2label[prediction_idx]
        if raw_label in ['joy', 'surprise']:
            return "positive", confidence
        elif raw_label in ['sadness', 'anger', 'fear']:
            return "negative", confidence
        else:
            return "neutral", confidence

# Инициализируем объект, который импортируем в API
model_service = SentimentClassifier()