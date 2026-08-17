from aportalsmp.gifts import collections, toShortName
from core.modules.auth_token import get_auth_token, client
from config import collections_ids

async def get_top_volume():
    token = await get_auth_token(client)
    gifts = await collections(limit=150, authData=token)
    sp = []
    for name, _ in collections_ids.items():
        try:
            sp.append((name, int(gifts.gift(name).day_volume), gifts.gift(name).floor_price))
        except Exception as e:
            print(f'{e}')
            continue
    sp.sort(key=lambda x: x[1], reverse=True)
    print(sp)
    return sp


async def volume_to_text(limit: int = 20) -> str:
    data = await get_top_volume()
    text = '<b>⌜‾‾‾‾ ТОП ПО ОБЪЕМУ ЗА 24 ЧАСА ‾‾‾‾⌝</b>\n\n'
    for x in range(limit):
        text += f'╠ <a href="t.me/nft/{toShortName(data[x][0])}-1">{data[x][0]}</a> - <b>{data[x][1]} | 📈 Floor price: {data[x][2]}⛛</b>\n'
    return text
