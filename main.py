import asyncio
from aiogram import Bot,Dispatcher
token="8200600603:AAECEEp9I0zlhfr5KxWDiRnoo10bZClPQj4"
bot = Bot(token=token)
dp=Dispatcher()
from handlers.User_private import user_router
from handlers.user_group import group_router
dp.include_router(user_router)
dp.include_router(group_router)


async def main():
    print('бот запущен')
    await dp.start_polling(bot)
asyncio.run(main())