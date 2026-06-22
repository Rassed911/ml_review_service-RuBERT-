import streamlit as st
import requests
import pymysql
import pandas as pd
from config.config import settings

st.set_page_config(page_title="ML Review Dashboard", layout="wide")
st.title("📊 Дашборд анализа отзывов маркетплейса")

# Настройка боковой панели для ввода новых данных
st.sidebar.header("📝 Добавить новый отзыв")
review_text = st.sidebar.text_area("Введите текст отзыва:")

if st.sidebar.button("Проанализировать"):
    if review_text.strip():
        # Отправляем запрос на наш FastAPI сервер
        with st.spinner("Нейросеть думает..."):
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/analyze", 
                    json={"text": review_text}
                )
                if response.status_code == 200:
                    st.sidebar.success("Успешно проанализировано!")
                else:
                    st.sidebar.error("Ошибка сервера")
            except Exception as e:
                st.sidebar.error(f"Не удалось связаться с API: {e}")
    else:
        st.sidebar.warning("Введите текст!")

# Отображение статистики из базы данных MySQL
st.subheader("📈 История и статистика из базы данных")

try:
    # Подключаемся напрямую к MySQL для чтения истории
    conn = pymysql.connect(
        host="localhost", # Извне Docker база доступна на localhost:3306
        user=settings.MYSQL_USER,
        password=settings.MYSQL_PASSWORD,
        database=settings.MYSQL_DB,
        port=settings.MYSQL_PORT
    )
    
    # Читаем данные в pandas DataFrame
    df = pd.read_sql("SELECT * FROM review_analyses ORDER BY created_at DESC", conn)
    conn.close()

    if not df.empty:
        # Метрики верхнего уровня
        col1, col2, col3 = st.columns(3)
        col1.metric("Всего отзывов", len(df))
        col2.metric("Позитивных 😊", len(df[df['sentiment'] == 'positive']))
        col3.metric("Негативных 😡", len(df[df['sentiment'] == 'negative']))

        # График распределения
        st.write("### Распределение тональности")
        sentiment_counts = df['sentiment'].value_counts()
        st.bar_chart(sentiment_counts)

        # Таблица с данными
        st.write("### Последние отзывы")
        st.dataframe(df[['review_text', 'sentiment', 'confidence', 'created_at']], use_container_width=True)
    else:
        st.info("База данных пока пуста. Отправьте первый отзыв через боковую панель!")

except Exception as e:
    st.error(f"Не удалось загрузить данные из MySQL: {e}")