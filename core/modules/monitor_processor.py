
from aportalsmp.gifts import marketActivity
from aiogram import Bot

from core.db.backdrops_floors import get_backdrop_floor
from core.db.models_floors import get_model_floor
from core.db.collections_info import get_collection_users

from core.filters.gifts import isIdBeauty, isItRare, isBgExpensive

from core.utils.gift_time_formatting import format_listing_time

from core.keyboards.gifts_kb import generate_kb_for_gift

from core.exceptions.token_error import TokenExpiredError

from config import *
import asyncio


activity_queue = asyncio.Queue()
message_queue = asyncio.Queue()

last_nft_id = None

async def poller(collections, token):
    global last_nft_id

    while True:
        print('polling...')
        try:
            activities = await marketActivity(
                sort="latest",
                activityType="listing",
                gift_name=collections,
                limit=100,
                authData=token
            )

            new_activities = []

            if last_nft_id is None:
                if activities:
                    last_nft_id = activities[0].nft.id

            else:
                for activity in activities:

                    if activity.nft.id == last_nft_id:
                        break

                    new_activities.append(activity)

                for activity in reversed(new_activities):
                    await activity_queue.put(activity)

                if activities:
                    last_nft_id = activities[0].nft.id

            print('polling finished...')
            await asyncio.sleep(0.4)
        

        except Exception as e:
            print(e)
            raise TokenExpiredError
        # finally:
            # print("poller finished")


async def processor():
    global temp_dict_of_nft_data
    while True:
        # try:
            activity = await activity_queue.get()

            nft = activity.nft

            if nft.name not in collection_names:
                continue

            nft_id = nft.id

            dct_id = len(temp_dict_of_nft_data) + 1

            temp_dict_of_nft_data[dct_id] = {'id': nft_id,
                                             'name': nft.name,
                                            'price': nft.price,
                                            'url': nft.photo_url,
                                            'tg_id': nft.tg_id}

            attrs = {
                attr["type"]: attr
                for attr in nft.attributes
            }

            model = attrs.get("model")
            model_floor = get_model_floor(f'{nft.name}', model['value'])

            symbol = attrs.get("symbol")

            backdrop = attrs.get("backdrop")
            backdrop_floor = '-'

            if backdrop['value'] in expensive_backdrops:
                backdrop_floor = get_backdrop_floor(
                    nft.name,
                    backdrop['value'],
                )

            text = ''

            listing_time = format_listing_time(activity.created_at)

            text += f"⌜‾‾‾‾‾‾‾ НОВЫЙ ЛОТ | <i>{listing_time}</i> ‾‾‾‾‾‾‾⌝\n"
            text += f"🎁 <a href='{nft.photo_url}'>{nft.name}</a> | <b>#{nft.tg_id} {isIdBeauty.IsIdBeauty(nft.tg_id)}</b>\n"
            text += f"💰 Цена: <b>{nft.price}</b>\n"
            text += f"📊 Флор: <b>{nft.floor_price}</b>\n"

            if model:
                text += f"👤 Модель: <b>{model['value']} ({model['rarity_per_mille']}%) | {isItRare.IsItRare(model['rarity_per_mille'])} | ({model_floor}⛛)</b>\n" # | ({model_floors[0]['price']}⛛)

            if symbol:
                text += f"⭐ Символ: <b>{symbol['value']} ({symbol['rarity_per_mille']}%)</b>\n"

            if backdrop:
                text += f"🎨 Фон: <b>{backdrop['value']} ({backdrop['rarity_per_mille']}%) | {isBgExpensive.IsBgExpensive(backdrop['value'])} | {isItRare.IsItRare(backdrop['rarity_per_mille'], backdrop['value'])}  | ({backdrop_floor}⛛)</b>\n\n" # | ({backdrop_floors[0]['price']}⛛)

            users = get_collection_users(nft.name)
            users = users[0].split(',') if users else None

            temp_dict_of_nft_data[dct_id]['text'] = text
            res = {
                'text': text,
                'gift_url': f'https://t.me/portals_market_bot/market?startapp=gift_{nft_id}',
                'users': users,
                'button_data': dct_id}

            await message_queue.put(res)
            activity_queue.task_done()
        # finally:
            # print("processor finished")


async def sender(bot: Bot, user_id: int | str):
    while True:
        res = await message_queue.get()
        users = res['users']

        if users:
            for user in users:
                if str(user_id) == str(user):
                    try:
                        await bot.send_message(
                            user,
                            res['text'],
                            parse_mode='HTML',
                            reply_markup=generate_kb_for_gift(res['gift_url'], res['button_data'])
                        )
                    except Exception as e:
                        print(f'{e}')
                    # finally:
                        # print("poller finished")
            await asyncio.sleep(1.5)
        message_queue.task_done()