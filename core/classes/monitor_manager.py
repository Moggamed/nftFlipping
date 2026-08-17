from core.modules.gifts_monitoring import gifts_monitoring
from config import collection_names, temp_dict_of_nft_data
from core.db.collections_info import get_collections

import asyncio

class MonitorManager:
    def __init__(self):
        self.task = None

    async def start(self, bot, user_id):
        global collection_names, temp_dict_of_nft_data
        temp_dict_of_nft_data = {}
        collection_names = get_collections()

        if self.task and not self.task.done():
            return

        self.task = asyncio.create_task(
            gifts_monitoring(bot, user_id)
        )

    async def stop(self):
        if self.task and not self.task.done():
            self.task.cancel()
            print(temp_dict_of_nft_data)
            try:
                await self.task
            except asyncio.CancelledError:
                pass

            self.task = None