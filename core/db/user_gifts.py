import sqlite3


def create_table():
    with sqlite3.connect('core/db/database.db') as db:
        cursor = db.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS user_gifts(
                       user_id INTEGER,
                       gift_id TEXT,
                       gift_name TEXT,
                       gift_url TEXT,
                       tg_id INTEGER,
                       buy_price REAL)''')
        

def get_user_gifts(user_id: int | str):
    with sqlite3.connect('core/db/database.db') as db:
        cursor = db.cursor()
        cursor.execute('''SELECT * FROM user_gifts WHERE user_id = ?''', (user_id, ))
        res = cursor.fetchall()
        return res


def add_user_gift(user_id, gift_id, gift_name, gift_url, tg_id, buy_price):
    with sqlite3.connect('core/db/database.db') as db:
        cursor = db.cursor()
        cursor.execute('''INSERT INTO user_gifts (user_id, gift_id, gift_name, gift_url, tg_id, buy_price) VALUES (?, ?, ?, ?, ?, ?)''',
                       (user_id, gift_id, gift_name, gift_url, tg_id, buy_price))


def delete_user_gift(gift_id):
    with sqlite3.connect('core/db/database.db') as db:
        cursor = db.cursor()
        cursor.execute('''DELETE FROM user_gifts WHERE gift_id = ?''', (gift_id, ))



create_table()
