from aiogram import Bot, Dispatcher, types, F
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message, CallbackQuery
from aiogram.filters import Command
import asyncio
from dotenv import load_dotenv
from deep_translator import GoogleTranslator
from db import init_db, set_user_lang, get_user_lang
import os


load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")# встав свій токен

bot = Bot(token=TOKEN)
dp = Dispatcher()


LANGUAGES = {
    "en": "Англійська",
    "uk": "Українська",
    "de": "Німецька",
    "fr": "Французька",
    "es": "Іспанська",
    "pl": "Польська"
}


@dp.message(Command("start"))
async def start(message: Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=name, callback_data=f"lang:{code}")]
        for code, name in LANGUAGES.items()
    ])
    await message.answer("🌍 Обери мову перекладу:", reply_markup=kb)


@dp.callback_query(F.data.startswith("lang:"))
async def set_lang(callback: CallbackQuery):
    lang_code = callback.data.split(":")[1]
    set_user_lang(callback.from_user.id, lang_code)
    await callback.message.edit_text(f"✅ Мову встановлено: {LANGUAGES[lang_code]}")
    await callback.answer("Мова збережена!")


@dp.message()
async def translate_message(message: Message):
    lang = get_user_lang(message.from_user.id)
    try:
        translated = GoogleTranslator(target=lang).translate(message.text)
        await message.answer(f"🔤 Переклад:\n{translated}")
    except Exception as e:
        await message.answer("⚠️ Помилка перекладу. Спробуй ще раз.")


async def main():
    init_db()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
