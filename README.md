#  Art Explorer

**Art Explorer** — веб-приложение на **Python (Flask)** для поиска и исследования произведений искусства из коллекций европейских музеев.

Пользователь может искать произведения по имени художника, эпохе или художественному стилю. Приложение получает данные через **Europeana API**, генерирует аналитическое описание на русском языке с помощью **Mistral AI**, а авторизованные пользователи могут сохранять понравившиеся работы в избранное.

---

## Возможности

-  Поиск произведений искусства по различным параметрам
-  Просмотр информации о произведениях
-  Генерация аналитического описания с помощью Mistral AI
-  Авторизация через Google OAuth 2.0
-  Сохранение произведений в избранное
- 💾Хранение пользовательских данных в PostgreSQL

---

##  Технологии

- Python
- Flask
- PostgreSQL
- SQLAlchemy
- Europeana API
- Mistral AI API
- Google OAuth 2.0
- HTML/CSS
- JavaScript

---

##  Структура проекта

```
art_explorer/
│
├── static/
├── templates/
├── .env.example
├── app.py
├── requirements.txt
└── README.md
```

---

## Установка

### 1. Клонировать репозиторий

```bash
git clone https://github.com/hodeika/art_explorer.git
cd art_explorer
```

### 2. Создать виртуальное окружение

```bash
python -m venv venv
```

### 3. Активировать окружение

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### 4. Установить зависимости

```bash
pip install -r requirements.txt
```

---

##  Настройка API

Для работы приложения необходимо получить API-ключи.

### Europeana API

1. Перейдите на https://apis.europeana.eu/api/apikey
2. Зарегистрируйтесь.
3. Получите API Key.

### Mistral AI

1. Зарегистрируйтесь на https://console.mistral.ai
2. Перейдите в раздел **API Keys**.
3. Создайте новый ключ.

### Google OAuth

1. Откройте https://console.cloud.google.com
2. Создайте проект.
3. Перейдите в **APIs & Services → Credentials**.
4. Создайте **OAuth 2.0 Client ID**.
5. Выберите тип **Web application**.
6. Добавьте Redirect URI:

```
http://127.0.0.1:5000/callback
```

---

##  Настройка переменных окружения

Скопируйте файл `.env.example`:

```bash
cp .env.example .env
```

Заполните его своими значениями:

```env
GOOGLE_CLIENT_ID=your_google_client_id
GOOGLE_CLIENT_SECRET=your_google_client_secret

MISTRAL_API_KEY=your_mistral_api_key
EUROPEANA_API_KEY=your_europeana_api_key

DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
DB_NAME=postgres
```

---

## Запуск проекта

```bash
python app.py
```

После запуска приложение будет доступно по адресу:

```
http://127.0.0.1:5001
```

---

## Интерфейс

### Главная страница

![Главная страница](images/homepage.png)

### Поиск произведений искусства

![Поиск](images/search.png)

### Результаты поиска

![Результат поиска 1](images/search_result1.png)

![Результат поиска 2](images/search_result2.png)

### Избранное

![Избранное](images/favorites.png)
