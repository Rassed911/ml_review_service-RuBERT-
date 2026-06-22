FROM python:3.10-slim

WORKDIR /app

#Критически важный шаг для работы с MySQL. Поскольку базовый образ очень чистый, в нем нет системных библиотек. 
#Эта команда устанавливает компилятор gcc и заголовочные файлы для MySQL, которые жизненно необходимы Python-библиотекам (например, mysqlclient или pymysql),
#чтобы успешно скомпилироваться.rm -rf ... в конце очищает кэш пакетного менеджера, чтобы уменьшить итоговый размер Docker-образа.
RUN apt-get update && apt-get install -y gcc default-libmysqlclient-dev pkg-config && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]