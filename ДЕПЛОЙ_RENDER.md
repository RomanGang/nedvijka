# 🚀 ДЕПЛОЙ НА RENDER.COM (10 МИНУТ)

## 📋 Предварительно:

1. ✅ GitHub аккаунт (есть ли у тебя?)
2. ✅ Email для Render.com
3. ✅ Telegram токен (уже добавлен!)

---

## 🎯 ПОШАГОВАЯ ИНСТРУКЦИЯ

### Шаг 1: Создать GitHub репозиторий

1. Перейти на https://github.com/new
2. Создать репозиторий `trudyagin-rent` (можешь назвать как угодно)
3. Нажать "Create repository"

### Шаг 2: Загрузить код на GitHub

```powershell
# В папке проекта:
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/ТВОЙ_USERNAME/trudyagin-rent.git
git push -u origin main
```

**ВАЖНО:** замени `ТВОЙ_USERNAME` на твой реальный username на GitHub!

### Шаг 3: Зарегистрироваться на Render.com

1. Перейти на https://render.com
2. Нажать "Sign Up"
3. Выбрать "Continue with GitHub"
4. Авторизоваться

### Шаг 4: Создать Worker на Render

1. В боковом меню нажать "New +"
2. Выбрать "Worker"
3. Найти свой репозиторий `trudyagin-rent`
4. Нажать "Connect"

### Шаг 5: Конфигурация Worker

**Заполнить поля:**

| Поле | Значение |
|------|---------|
| **Name** | `trudyagin-rent-bot` |
| **Runtime** | `Python 3.12` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `cd backend && python bot.py` |
| **Region** | `Oregon` (или где угодно) |

### Шаг 6: Добавить переменную окружения

1. Scroll down до "Environment Variables"
2. Нажать "Add Environment Variable"
3. Заполнить:
   - **Key:** `TOKEN`
   - **Value:** `8737828703:AAEC_t2-8mwD8lOocPWIdaG81vCiCOvXk0Y`

### Шаг 7: Создать и запустить

1. Нажать "Create Worker"
2. Ждать несколько минут пока деплоится
3. Если всё зелёное ✅ - готово!

---

## ✅ ПРОВЕРКА

Когда бот запущен на Render:

1. **Открыть Logs**: можешь видеть вывод бота
2. **Telegram тест**: открыть бота и отправить `/start`
3. **Должно работать!** 🎉

---

## 🔥 БОТ БУДЕТ РАБОТАТЬ 24/7! 

На Render.com worker запускается бесплатно и работает 24/7! 🚀

---

## ⚠️ ПОМОЩЬ

### Ошибка при деплое?

**Вариант A:** Проверить Logs на Render
- Зайти в Worker → Logs
- Прочитать что там написано
- Обычно ошибка в конфигурации

**Вариант B:** Переделать конфиг
- Синхронизировать с GitHub (`git push`)
- Нажать на Render "Redeploy"

### Бот не отвечает в Telegram?

1. Проверь Logs на Render - есть ли ошибки?
2. Может быть Telegram API заблокирован?
3. Попробуй включить VPN

---

## 📊 ИТОГОВАЯ АРХИТЕКТУРА

```
Github (твой код)
  ↓
Render.com (запускает бота)
  ↓
Telegram API
  ↓
Пользователи в Telegram
```

**НА RENDER.COM БОТ РАБОТАЕТ ВСЕГДА!** ✅

---

## 🎁 БОНУС: Frontend

Когда бот на Render работает, можешь развернуть фронтенд на:
- **Vercel** (самое быстрое)
- **Netlify** (простое)
- **GitHub Pages** (бесплатно)

И обновить URL в bot.py!

---

**УДАЧИ! 🚀**
