from aportalsmp.gifts import buy
from core.modules.auth_token import get_auth_token, client


async def buy_nft(gift_id: str, price: int | float):
    token = await get_auth_token(client)
    if not await buy(nft_id=gift_id.id, price=price, authData=token):
        print('NFT Successfully bought')
    else:
        print('NFT buy error...')
    # will print None if the gift has been bought successfully