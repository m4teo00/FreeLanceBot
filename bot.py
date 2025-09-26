import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import openai

# 🔑 Tokeni
API_TOKEN = "8495314340:AAEGgO82Ms8KfH7k3v_rmVI8_4Jzvn8plqM"
OPENAI_API_KEY = "sk-proj-2fVXeKrWypxBUkZn6kTllOWcV5Y8aBj3TMZqoC498qM98wmMXJUeLKWVlvjY1oEkHvpz8NmYqdT3BlbkFJttMOe34m48u66M-"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Podesi OpenAI
openai.api_key = OPENAI_API_KEY

# 📌 Glavni meni
def main_menu():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📘 Besplatne informacije", callback_data="free_info")],
        [InlineKeyboardButton(text="💎 Premium sadržaj", callback_data="premium")],
        [InlineKeyboardButton(text="🤖 Postavi pitanje", callback_data="ask_ai")]
    ])
    return keyboard

# Handler za /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    print(f"✅ /start od @{message.from_user.username}")
    await message.answer("👋 Dobrodošao u Freelance Bota!\nIzaberi opciju ispod:", reply_markup=main_menu())

# Handler za /help
@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer("📌 Opcije:\n/start - pokreće bota\n/help - lista komandi")

# Handler za klik na tipke
@dp.callback_query()
async def handle_menu(callback: types.CallbackQuery):
    if callback.data == "free_info":
        text = (
            "📘 BESPLATNE INFORMACIJE\n\n"
            "✅ Najbolje platforme: Upwork, Fiverr, Freelancer, Toptal\n"
            "✅ Za početak koristi Fiverr (lakše doći do prvih klijenata)\n"
            "✅ Obavezno napravi portfolio na Behance/LinkedIn\n"
            "✅ Radi male poslove za dobre recenzije – reputacija je ključ\n"
        )
        await callback.message.answer(text)

    elif callback.data == "premium":
        text = (
            "💎 PREMIUM SADRŽAJ\n\n"
            "📂 U pripremi su PDF vodiči:\n"
            " - Kako doći do prvih 100$ online\n"
            " - Najbolji alati za freelancere\n"
            " - Šabloni za komunikaciju sa klijentima\n\n"
            "👉 Premium uskoro dostupan!"
        )
        await callback.message.answer(text)

    elif callback.data == "ask_ai":
        await callback.message.answer("🤖 Pošalji mi svoje pitanje vezano za freelancing, i AI će ti odgovoriti!")

    await callback.answer()

# Handler za AI pitanja
@dp.message()
async def ai_chat(message: types.Message):
    try:
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=message.text,
            max_tokens=200,
            temperature=0.7
        )
        answer = response.choices[0].text.strip()
        await message.answer(f"🤖 AI odgovor:\n\n{answer}")
    except Exception as e:
        await message.answer("⚠️ Došlo je do greške sa AI servisom.")
        print("AI ERROR:", e)

# Glavna funkcija
async def main():
    print("🚀 Bot je pokrenut...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())