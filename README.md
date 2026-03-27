# Trudyagin Rent — MVP платформа аренды квартир

> **Быстрая аренда за 60 секунд через Telegram**

## 🎯 О проекте

Это MVP (minimum viable product) платформы для аренды квартир с интеграцией Telegram Bot. Идеально подходит для быстрого запуска бизнеса.

## 📂 Структура файлов

```
Kvartet/
├── 📖 БЫСТРЫЙ_СТАРТ.md     ⭐ Начни отсюда! (3 шага)
├── 📖 ЗАПУСК.md            Подробная инструкция
├── 📖 ДЕПЛОЙ.md            Как развернуть на хостинге
├── 📖 ИЗМЕНЕНИЯ.md         Что было улучшено
├── 📖 README.md            Этот файл
├── requirements.txt         Зависимости Python
│
├── 🤖 backend/
│   └── bot.py             Telegram бот (Python)
│
├── 🎨 frontend/
│   ├── index.html         Главная страница
│   └── app.js             Логика приложения
│
└── 🗄️ database/
    └── db.db              SQLite база (создается автоматически)
```

## ⚡ Быстрый старт (30 сек)

```bash
# 1. Установка
pip install -r requirements.txt

# 2. Запуск
cd backend
python bot.py

# 3. Тестирование
# Откройте Telegram → найдите @TrudyaginRentBot → /start
```

## 🎨 Фишки

✨ **Быстрая бронь** - 15-минутный резерв  
🔥 **Горящие предложения** - актуальные объявления  
📱 **Telegram WebApp** - встроенное приложение в боте  
🎯 **MVP для бизнеса** - минимум, но достаточно  

## 🔧 Технический стек

| Компонент | Технология |
|-----------|-----------|
| **Backend** | Python 3.8+ |
| **Bot Framework** | python-telegram-bot 20.5 |
| **Frontend** | HTML5 + Vanilla JS |
| **Database** | SQLite3 |
| **UI Framework** | Gradient CSS |

## 📊 БД Схема

### Таблица `users`
```sql
id INTEGER PRIMARY KEY
tg_id INTEGER UNIQUE
role TEXT (user/owner/admin)
rating REAL DEFAULT 5
```

### Таблица `flats`
```sql
id INTEGER PRIMARY KEY
title TEXT
city TEXT
district TEXT
price INTEGER
owner_id INTEGER
status TEXT (active/rented/inactive)
```

### Таблица `bookings`
```sql
id INTEGER PRIMARY KEY
flat_id INTEGER
user_id INTEGER
status TEXT
expires_at TEXT (ISO format)
```

## 🎮 Функционал

### ✅ Реализовано
- Поиск квартир по городам
- Просмотр примеров (примеры в БД)
- Быстрая бронь
- Красивый интерфейс
- Работа с SQLite

### 🔄 В разработке
- Добавление объявлений владельцами
- Система платежей
- Рейтинговая система
- Чат между пользователями

### 🚀 Планы
- Мобильное приложение
- AI-рекомендации
- Лидборд площадок

## 🌐 Развертывание

### Локально (для тестирования)
```bash
python backend/bot.py
# Работает локально, при закрытии терминала бот выключится
```

### На хостинге (для боев)
详 см. **ДЕПЛОЙ.md** для инструкций по развертыванию на:
- Railway.app
- Render.com
- Heroku
- VPS

## 🔐 Безопасность

⚠️ **ВАЖНО:** Никогда не коммитьте токены!

```bash
# .gitignore
TOKEN
*.db
__pycache__/
.env
```

## 📖 Документация

| Файл | Назначение |
|------|-----------|
| [БЫСТРЫЙ_СТАРТ.md](./БЫСТРЫЙ_СТАРТ.md) | 3-шаговый старт |
| [ЗАПУСК.md](./ЗАПУСК.md) | Полная документация |
| [ДЕПЛОЙ.md](./ДЕПЛОЙ.md) | Гайд по развертыванию |
| [ИЗМЕНЕНИЯ.md](./ИЗМЕНЕНИЯ.md) | История улучшений |

## 💡 Примеры использования

### Запуск бота
```bash
cd backend
python bot.py
```

### Добавить квартиру в БД
```python
c.execute('''
    INSERT INTO flats(title, city, district, price, owner_id, status)
    VALUES(?, ?, ?, ?, ?, ?)
''', ('Уютная 1-комн', 'Москва', 'Центр', 50000, 123, 'active'))
conn.commit()
```

## 📞 Поддержка

Для вопросов и предложений - создавайте Issues в репозитории.

## 📄 Лицензия

MIT License - используйте свободно в личных и коммерческих проектах

## 🚀 Статус разработки

```
🟢 Backend:    Готово ✓
🟢 Frontend:   Готово ✓
🟢 Database:   Готово ✓
🟡 Hosting:    Требуется
🟡 Payments:   Требуется
```

**Текущая версия:** 1.0 MVP  
**Последнее обновление:** Март 2026

---

**Готово к запуску! Читайте БЫСТРЫЙ_СТАРТ.md 🚀**
