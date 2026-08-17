from aportalsmp.gifts import marketActivity
from aportalsmp.auth import authDataError
from aiogram import Bot, types

from core.modules.monitor_processor import poller, processor, sender
from core.modules.auth_token import get_auth_token, client

from core.db.collections_info import get_user_collections

from core.keyboards.user_kb import restart_monitoring_kb

from core.exceptions.token_error import TokenExpiredError

import asyncio



async def gifts_monitoring(bot: Bot, user_id: str | int):
    token = await get_auth_token(client)
    collection_names = get_user_collections(user_id)
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(poller(collection_names, token))
            tg.create_task(processor())
            tg.create_task(sender(bot, user_id))
    except* TokenExpiredError:
        await bot.send_message(user_id, 'Процесс мониторинга автоматически завершился. Перезапустите его, если хотите продолжить работу',
                           reply_markup=restart_monitoring_kb)
    except* Exception as eg:
        import traceback

        print("=" * 80)
        traceback.print_exception(eg)
        print("=" * 80)