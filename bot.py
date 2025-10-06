from aiogram import Bot, Dispatcher, types, executor
import os
import json

# توکن از تنظیمات Heroku خونده میشه
TOKEN = os.getenv("TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

# فایل کاربران مجاز
ALLOWED_FILE = "allowed_users.json"

# اگر فایل نبود، درستش کن
if not os.path.exists(ALLOWED_FILE):
    with open(ALLOWED_FILE, "w") as f:
        json.dump([], f)

def load_allowed_users():
    with open(ALLOWED_FILE, "r") as f:
        return json.load(f)

@dp.message_handler(commands=["start"])
async def start_handler(message: types.Message):
    user_id = message.from_user.id
    allowed_users = load_allowed_users()

    if user_id in allowed_users:
        await message.answer("✅ دسترسی دارید، خوش آمدید!")
    else:
        await message.answer("❌ شما اجازه دسترسی به این ربات را ندارید.")

if __name__ == "__main__":
    executor.start_polling(dp)
