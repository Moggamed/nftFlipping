ratings = {'Black' : '🌟🌟🌟',
           'Onyx Black' : '🌟🌟',
           'Midnight Blue' : '🌟',}

def IsItRare(rarity: str, bg: str | None = None):
    '''
    Проверяет редкость модели/символа/фона
    Вовзвращает 🌟🌟🌟 / 🌟 / 💩
    '''

    rarity = float(rarity)
    Expensive_backgrounds = ['Black', 'Onyx Black', 'Midnight Blue']
    if (not bg) or (bg not in Expensive_backgrounds):
        if rarity <= 1:
            return '🌟🌟🌟'
        elif 1 < rarity:
            return '💩'
    else:
        return ratings[bg]