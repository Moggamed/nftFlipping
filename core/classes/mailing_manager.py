from core.modules.mailing import mailing

import asyncio

class MailingManager:
    def __init__(self):
        self.task: asyncio.Task | None = None

    async def start(self, user_id: int | str, text: str, interval: int | float):
        if self.task and not self.task.done():
            return False

        self.task = asyncio.create_task(
            mailing(user_id, text, interval)
        )

        return True

    async def stop(self):
        if not self.task or self.task.done():
            return False

        self.task.cancel()

        try:
            await self.task
        except asyncio.CancelledError:
            pass

        self.task = None
        return True

    @property
    def is_running(self):
        return self.task is not None and not self.task.done()