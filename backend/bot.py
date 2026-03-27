
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes
import sqlite3, datetime

TOKEN = "8737828703:AAEC_t2-8mwD8lOocPWIdaG81vCiCOvXk0Y"

conn = sqlite3.connect('database/db.db', check_same_thread=False)
c = conn.cursor()

# Tables
c.execute('CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, tg_id INTEGER UNIQUE, role TEXT, rating REAL DEFAULT 5)')
c.execute('CREATE TABLE IF NOT EXISTS flats(id INTEGER PRIMARY KEY, title TEXT, city TEXT, district TEXT, price INTEGER, owner_id INTEGER, status TEXT)')
c.execute('CREATE TABLE IF NOT EXISTS bookings(id INTEGER PRIMARY KEY, flat_id INTEGER, user_id INTEGER, status TEXT, expires_at TEXT)')
conn.commit()

# Add sample data
def init_sample_data():
    c.execute('DELETE FROM flats')  # очистить для примера
    flats = [
        ('🔥 Студия в центре Москвы', 'Москва', 'Центр', 30000, 123, 'active'),
        ('⚡ 2-комн в эконом районе', 'Москва', 'Строгино', 22000, 124, 'active'),
        ('💎 Люкс апартаменты', 'Екатеринбург', 'Центр', 25000, 125, 'active'),
        ('🏡 Уютная 1-комн', 'Казань', 'Приокский', 18000, 126, 'active'),
    ]
    for flat in flats:
        c.execute('INSERT OR IGNORE INTO flats(title, city, district, price, owner_id, status) VALUES(?,?,?,?,?,?)', flat)
    conn.commit()

# Start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    tg_id = update.effective_user.id
    
    # Add user to DB
    c.execute('INSERT OR IGNORE INTO users(tg_id, role) VALUES(?,?)', (tg_id, 'user'))
    conn.commit()
    
    init_sample_data()  # инициализировать примеры
    
    kb = [
        [InlineKeyboardButton("🔥 Найти жильё", callback_data="rent")],
        [InlineKeyboardButton("🏠 Сдать жильё", callback_data="owner")],
        [InlineKeyboardButton("Открыть приложение", web_app=WebAppInfo(url="https://your-domain.com/index.html"))]
    ]
    await update.message.reply_text("Trudyagin Rent — аренда за 60 секунд\n\nТекущий статус: MVP (тестирование)\nТокен активен ✓", reply_markup=InlineKeyboardMarkup(kb))

# Menu
async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()

    if q.data == "rent":
        c.execute('SELECT id, title, city, price FROM flats WHERE status="active" LIMIT 5')
        flats = c.fetchall()
        text = "🔥 **Горящие предложения:**\n\n"
        for flat in flats:
            text += f"🏠 {flat[1]}\n   📍 {flat[2]}\n   💰 {flat[3]}₽\n\n"
        if not flats:
            text = "К сожалению, квартир не найдено. Попроби позже!"
        await q.edit_message_text(text, parse_mode='Markdown')
    elif q.data == "owner":
        await q.edit_message_text("Функция добавления квартир скоро будет доступна! 🏗️")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(menu))

# Запуск с обработкой ошибок
import time

if __name__ == '__main__':
    try:
        print("🤖 Бот запускается...")
        print("⏳ Подключение к серверам Telegram...")
        app.run_polling(allowed_updates=["message", "callback_query"])
    except Exception as e:
        print(f"❌ Ошибка подключения: {e}")
        print("\n⚠️ Возможные решения:")
        print("1. Проверьте интернет соединение")
        print("2. Проверьте что Telegram не заблокирован ISP")
        print("3. Используйте VPN если Telegram заблокирован")
        print("4. Проверьте что токен верный")
        time.sleep(5)
        exit(1)
