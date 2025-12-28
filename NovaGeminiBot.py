import logging
from aiogram import Bot, Dispatcher, executor, types
from dotenv import load_dotenv
import os
from google import genai

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

class Reference:
    def __init__(self) -> None:
        self.response = ""

reference = Reference()

bot = Bot(token=TELEGRAM_BOT_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=["start"])
async def welcome(message: types.Message):
    await message.reply("Hi 👋 I am Nova Gemini AI Bot. How can I assist you?")

def clear_past():
    reference.response = ""

@dp.message_handler(commands=["clear"])
async def clear(message: types.Message):
    clear_past()
    await message.reply("🧹 Cleared conversation context.")

@dp.message_handler(commands=["help"])
async def helper(message: types.Message):
    await message.reply(
        "/start - Start Bot\n"
        "/clear - Clear conversation\n"
        "/help - Help menu"
    )

@dp.message_handler()
async def chat_with_gemini(message: types.Message):
    try:
        print(f">>> USER : {message.text}")

        prompt = f"{reference.response}\nUser: {message.text}\nAI:"

        response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=prompt
        )

        reply = response.text
        reference.response += f"\nUser: {message.text}\nAI: {reply}"

        print(f">>> GEMINI : {reply}")
        await message.answer(reply)

    except Exception as e:
        print("❌ GEMINI ERROR:", e)
        await message.reply("⚠️ Gemini failed to respond. Check console.")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
