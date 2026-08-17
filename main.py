from aiogram import Bot, Dispatcher
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.interval import IntervalTrigger 


from core.modules.floors_updater import update_all_floors
from core.modules.mailing import mailing_app

from core.routers import user

from config import *
import asyncio


async def main():
    bot = Bot(token=bot_token)

    scheduler = AsyncIOScheduler()
    scheduler.add_job(
        update_all_floors,
        trigger=IntervalTrigger(minutes=15)
    )
    scheduler.start()

    dp = Dispatcher()
    dp.include_router(user.router)

    await mailing_app.start()

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


    

if __name__ == '__main__':
    asyncio.run(main())