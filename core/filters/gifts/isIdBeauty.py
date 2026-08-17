def IsIdBeauty(id: int):

    '''
    Проверяет ID на "красоту".
    Возвращает 🎰🎰🎰 или 💩
    '''

    if id <= 10:
        return '🎰🎰🎰'
    elif 100 <= id <= 1000 and id % 100 == 0:
        return '🎰🎰🎰'
    elif 1000 <= id <= 10000 and id % 1000 == 0:
        return '🎰🎰🎰'
    elif 10000 <= id <= 100000 and id % 1000 == 0:
        return '🎰🎰🎰'
    elif 100000 <= id and id % 10000 == 0:
        return '🎰🎰🎰'
    else:
        id = str(id)
        id_list = id.replace('', '.').split('.')
        id_list = id_list[1:-1]
        if len(set(id_list)) == 1:
            return '🎰🎰🎰'
        elif len(id_list) == 3 and id_list[0] == id_list[2]:
            return '🎰🎰🎰'
        elif len(id_list) == 5 and id_list[0] == id_list[4] and id_list[1] == id_list[3]:
            return '🎰🎰🎰'
        else:
            return '💩'