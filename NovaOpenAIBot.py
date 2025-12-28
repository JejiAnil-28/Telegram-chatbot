import logging
from aiogram import Bot,Dispatcher,executor,types
from dotenv import load_dotenv
import os
import openai
import sys

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


class Reference:
    '''
    A clas to store previously respone from from the openAi API
    '''
    def __init__(self)-> None:
        self.response = ""


reference = Reference()
model_name = "gpt-4o-mini"


# Initialize bot and dispatcher
bot = Bot(token = TELEGRAM_BOT_TOKEN)
dp = Dispatcher(bot)


@dp.message_handler(commands=['start'])
async def welcome(message: types.Message):
    """
    This handler receives messages with `/start` command
    """
    await message.reply("Hi\n I am NovaOpenAIBot. How can i assist you ?")

def clear_past():
    """
    A function to clear the previous conversation and context.
    """
    reference.response = ""

@dp.message_handler(commands=['clear'])
async def clear(message: types.Message):
    """
    This handler to clear the previous conversation and context.
    """
    clear_past()
    await message.reply("I've Cleared the past conversation and context.")


@dp.message_handler(commands=['help'])
async def helper(message: types.Message):
    """
    This handler to display the help memu.
    """
    help_command = """
    Hi There , I'm OpenAI Telegram bot ! Please follow these commands -
    /start - to start the conversation 
    /clear - to Clear the past conversation and context.
    /help - to get this help memu.
    T hope this helps. :)
    """
    await message.reply(help_command)

@dp.message_handler()
async def chatgpt(message: types.Message):
    try:
        print(f">>> USER : \n\t{message.text}")

        response = openai.ChatCompletion.create(
            model=model_name,
            messages=[
                {"role": "system", "content": reference.response},
                {"role": "user", "content": message.text}
            ]
        )

        reference.response = response['choices'][0]['message']['content']
        print(f">>> chatGPT : \n\t{reference.response}")

        await bot.send_message(chat_id=message.chat.id, text=reference.response)

    except Exception as e:
        print("❌ OpenAI ERROR:", e)
        await message.reply("⚠️ OpenAI failed to respond. Check console.")

if __name__ == "__main__":
    executor.start_polling(dp,skip_updates=True)