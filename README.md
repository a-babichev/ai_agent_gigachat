# 🤖 Telegram AI Bot (GigaChat + Aiogram)

Асинхронный Telegram-бот с интеграцией GigaChat, построенный на **aiogram** с использованием принципов **Clean Architecture**.

Бот умеет:

* 💬 Общаться с пользователем через AI (GigaChat)
* 🌤 Показывать погоду по запросу
* 🐱 Отправлять случайные картинки котиков

---

## 🚀 Стек технологий

* Python 3.10+
* aiogram (Telegram Bot API)
* LangChain + GigaChat
* aiohttp (асинхронные HTTP-запросы)
* dotenv (управление переменными окружения)

---

## 📁 Структура проекта

```
project/
│
├── app/
│   ├── bot/
│   │   ├── handlers/       # Обработчики сообщений
│   │   ├── keyboards/      # Клавиатуры
│   │   └── middlewares/    # Middleware (опционально)
│   │
│   ├── services/           # Бизнес-логика
│   │   ├── ai_service.py
│   │   ├── weather_service.py
│   │   └── image_service.py
│   │
│   ├── core/              # Конфиги и инфраструктура
│   │   ├── config.py
│   │   └── logging.py
│   │
│   └── main.py            # Точка входа приложения
│
├── .env                   # Переменные окружения
├── requirements.txt
└── run.py                 # Запуск проекта
```

---

## ⚙️ Установка

### 1. Клонирование репозитория

```
git clone https://github.com/your-username/your-project.git
cd your-project
```

### 2. Создание виртуального окружения

```
python -m venv venv
source venv/bin/activate      # Linux / macOS
venv\Scripts\activate         # Windows
```

### 3. Установка зависимостей

```
pip install -r requirements.txt
```

---

## 🔑 Настройка

Создай файл `.env` в корне проекта:

```
BOT_TOKEN=your_telegram_bot_token
AUTH_KEY=your_gigachat_api_key
```

---

## ▶️ Запуск

```
python run.py
```

После запуска бот начнет принимать сообщения в Telegram.

---

## 💡 Примеры использования

* `/start` — запуск бота
* `🐱 Котик` — случайное изображение кота
* `Какая погода в Москве?` — информация о погоде
* Любой текст — ответ от AI

---

## 🧠 Архитектура

Проект построен по принципам **Clean Architecture**:

* **Handlers** — только обработка Telegram-событий
* **Services** — бизнес-логика (AI, погода, изображения)
* **Core** — конфигурация и инфраструктура

Такой подход позволяет:

* легко тестировать код
* масштабировать проект
* заменять отдельные части без переписывания всего приложения

---

## 🔒 Обработка ошибок

* Все внешние API вызовы защищены try/except
* Ограничение длины сообщений (до 4000 символов)
* Логирование ошибок

---

## 📈 Возможные улучшения

* Redis (кэш + FSM)
* PostgreSQL (хранение пользователей)
* Docker + docker-compose
* Webhook вместо polling
* Rate limiting (защита от спама)
* CI/CD (GitHub Actions)

---

## 🐳 Docker (опционально)

Пример запуска через Docker:

```
docker build -t telegram-bot .
docker run -d --env-file .env telegram-bot
```

---

## 👨‍💻 Автор

Разработано как pet-проект для изучения:

* асинхронного Python
* работы с LLM
* построения архитектуры приложений

---

## 📄 Лицензия

MIT License
