from pyrogram import Client
from pyrogram.raw.functions.messages import RequestAppWebView
from pyrogram.raw.types import InputBotAppShortName, InputUser
from urllib.parse import unquote

from config import api_hash, api_id, system_version

client = Client('main', api_id, api_hash, system_version=system_version)

async def get_auth_token(client: Client):
    async with client:
        bot_entity = await client.get_users('portals')
        peer = await client.resolve_peer('portals')
        bot = InputUser(user_id=bot_entity.id, access_hash=peer.access_hash)
        bot_app = InputBotAppShortName(bot_id=bot, short_name='market')
        web_view = await client.invoke(
            RequestAppWebView(
                peer=peer,
                app=bot_app,
                platform="android",
            )
        )
        init_data = unquote(web_view.url.split('tgWebAppData=', 1)[1].split('&tgWebAppVersion', 1)[0])
        token = f'tma {init_data}'
        return token