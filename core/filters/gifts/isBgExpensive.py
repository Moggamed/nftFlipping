def IsBgExpensive(bg: str):

    '''
    Входит ли цвет фона в тройку дорогих?
    Возвращает 💎💎💎 или ❌
    '''

    Expensive_backgrounds = ['Black', 'Onyx Black', 'Midnight Blue']
    if bg in Expensive_backgrounds:
        return '💎💎💎'
    return '❌'