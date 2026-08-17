from aportalsmp.gifts import search

async def get_floors_universal(
    collection_name: str,
    filter: str,
    name: str,
    auth_data: str
):
    """
    Возвращает информацию о флоре указанного фона
    в указанной коллекции.

    Возвращает dict либо None.
    """

    data = None

    if filter == 'backdrops':
        data = await search(offset=0, limit=10, gift_name=collection_name,
                            backdrop=name, authData=auth_data)
    elif filter == 'symbols':
        data = await search(offset=0, limit=10, gift_name=collection_name,
                            symbol=name, authData=auth_data)
    else:
        data = await search(offset=0, limit=10, gift_name=collection_name,
                            model=name, authData=auth_data)

    lst = []
    for i in data:
        lst.append(i.toDict())

    return lst



# async def main():
#     result = await get_floors_universal(
#         collection_name="Lol pop",
#         filter='models',
#         name="vanilla swirl",
#         auth_data=token
#     )

#     if result:
#         print(result)
#         print(f"Фон: {result['name']}")
#         print(f"Флор: {result['floor_price']} TON")
#         print(f"Редкость: {result['rarityPermille']}‰")
#     else:
#         print("Такой фон не найден.")

# asyncio.run(main())
