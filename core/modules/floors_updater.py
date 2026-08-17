from aportalsmp.gifts import search, filterFloors
from core.db.models_floors import update_model_floor, add_model_floor   
from core.db.backdrops_floors import update_backdrop_floor, add_backdrop_floor
from core.modules.auth_token import client, get_auth_token
from config import expensive_backdrops, collections_ids

import asyncio



async def update_model_floors():
    token = await get_auth_token(client)
    for name, _ in collections_ids.items():
        data = await filterFloors(gift_name=name, authData=token)
        for model_data in data['models']:
            update_model_floor(name, model_data['name'], model_data.get('floor_price', 0))


async def update_backdrop_floors():
    token = await get_auth_token(client)
    for name, _ in collections_ids.items():
        for bk in expensive_backdrops:
            data = await search(gift_name=name, backdrop=bk, authData=token)
            if data:
                update_backdrop_floor(name, bk, data[0].price)
            else:
                update_backdrop_floor(name, bk, 0)

            await asyncio.sleep(0.5)


async def update_all_floors():
    print('Обновление флоров')
    await update_model_floors()
    await update_backdrop_floors()

