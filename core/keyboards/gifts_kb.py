from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from core.db.collections_info import get_collections


def generate_kb_for_gift(gift_url: str, inDict_id: int):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text='Купить',
                    callback_data=f'buy={inDict_id}'
                ),
                InlineKeyboardButton(
                    text='Оффер',
                    callback_data=f'send_offer={inDict_id}'
                )
            ],
            [
                InlineKeyboardButton(
                    text='Portals',
                    url=gift_url
                )
            ],
            [
                InlineKeyboardButton(
                    text='Назад',
                    callback_data='back_main'
                )
            ]
        ]
    )


def generate_kb_list_for_monitoring(user_id: int | str):
    collections = get_collections()
    kb = []
    row = []
    for collection in collections:
        collection_users = collection['collection_users'].split(',')
        row.append(InlineKeyboardButton(
            text=f"{'🟢' if str(user_id) in collection_users else '🔴'}{collection['collection_name'].upper()}",
            callback_data=f"turn={collection['collection_name']}"
        ))
        if len(row) == 3:
            kb.append(row)
            row = []
    
    return InlineKeyboardMarkup(inline_keyboard=kb)
