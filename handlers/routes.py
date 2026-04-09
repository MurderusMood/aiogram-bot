from aiogram import Router, types, F, Bot
from aiogram.filters import Command
from aiogram.types import Message
import asyncio

router = Router()


subscribers = set()

async def notifier(bot: Bot):
    while True:
        if subscribers:
            for user_id in list(subscribers):
                try:
                    await bot.send_message(user_id, "Standart notification")
                except Exception:
                    pass

        await asyncio.sleep(10)

@router.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "Hello\n" 
        "I can help you with rasilca\n\n"
        "Comands\n"
        "/subscribe - subscribe to notifications\n"
        "/unsubscribe - unsuscribe\n"
        "/subscribers - the list of subscribers"
    )
    

@router.message(Command("subscribe"))
async def subscribe(message: Message):
    user_id = message.from_user.id

    subscribers.add(user_id)

    await message.answer("You are subscribed")


@router.message(Command("unsubscribe"))
async def unsubscribe(message: Message):
    user_id = message.from_user.id

    subscribers.discard(user_id)

    await message.answer("You are unsuscribed")


@router.message(Command("subscribers"))
async def subscribers_cmd(message: Message):
    if not subscribers:
        await message.answer("No one")
        return
    
    text = "Folowers\n"
    for uid in subscribers:
        text += f"{uid}\n"
    await message.answer(text)


   
