import asyncio
from pyrogram import Client
from pyrogram.enums.parse_mode import ParseMode
from pyrogram.errors import (
    FloodWait,
    PeerIdInvalid,
    ChatWriteForbidden,
    UserIsBlocked,
    RPCError
)
from core.db.user_chats import get_user_chats
from config import api_id, api_hash, system_version

mailing_app = Client(
    "mailing",
    api_id=api_id,
    api_hash=api_hash,
    system_version=system_version
)


TEXT = '''ПРОДАМ <a href="http://t.me/nft/ChillFlame-381635">НФТ</a> (<a href="https://t.me/mrkt/app?startapp=0293d81f816c4909899274dc51fc1ae4">МРКТ</a>) ЗА 4.5 ТОН

рассматриваю адекватные офферы.\n\nРазослано с помощью <a href="t.me/Convertor_cc_bot">NFT Flip Bot</a>'''



async def get_chat_id(app: Client, username: str) -> int | None:
    username = username.removeprefix("@")

    try:
        chat = await app.get_chat(username)
        return chat.id
    except RPCError as e:
        print(f"Ошибка: {e}")
        return None


async def get_chat_ids(app: Client, user_id: int | str):
    chats = get_user_chats(user_id)
    res = []
    for chat in chats:
        id = await get_chat_id(app, chat)
        res.append({'id': id,
                    'username': chat})

    return res


from pyrogram.errors import (
    FloodWait,
    PeerIdInvalid,
    ChatWriteForbidden,
    UserIsBlocked,
    UserAlreadyParticipant,
)

async def mailing(user_id: int | str, text: str, interval: int | float):
    chats = await get_chat_ids(mailing_app, user_id)

    while True:

        for chat in chats:
            try:
                try:
                    await mailing_app.join_chat(chat["username"])
                    print(f"[+] Вступил в {chat['username']}")
                    await asyncio.sleep(5)  # Даем Telegram немного времени
                except UserAlreadyParticipant:
                    print(f"[=] Уже состоит в {chat['username']}")

                # Отправляем сообщение
                await mailing_app.send_message(chat["id"], TEXT, parse_mode=ParseMode.HTML)
                print(f"[+] Отправлено в {chat['username']}")

                # Небольшая задержка между чатами
                await asyncio.sleep(1)

            except FloodWait as e:
                print(f"FloodWait: ждем {e.value} сек.")
                await asyncio.sleep(e.value)

            except (PeerIdInvalid, ChatWriteForbidden, UserIsBlocked) as e:
                print(f"[-] Не удалось отправить в {chat['username']}: {e}")

            except Exception as e:
                print(f"[!] Ошибка при обработке {chat['username']}: {e}")
            
            except asyncio.CancelledError:
                raise

            except Exception as e:
                print("Ошибка рассылки:", e)
        
        await asyncio.sleep(interval*60)


# async def main(user_id: str | int):
#     await mailing(user_id)


