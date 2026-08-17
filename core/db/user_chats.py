import sqlite3


def create_table():
    with sqlite3.connect('core/db/database.db') as db:
        cursor = db.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS user_chats(
                       user_id INTEGER,
                       chatname TEXT)''')


def add_user_chat(user_id: int | str, chatname: str):
    with sqlite3.connect('core/db/database.db') as db:
        cursor = db.cursor()
        cursor.execute('''INSERT INTO user_chats (user_id, chatname) VALUES (?, ?)''',
                       (user_id, chatname))


def get_user_chats(user_id: int | str):
    with sqlite3.connect('core/db/database.db') as db:
        cursor = db.cursor()
        cursor.execute('''SELECT * FROM user_chats WHERE user_id = ?''', (user_id, ))
        res = cursor.fetchall()
        print(res)
        if not res:
            return None
        return [x[1] for x in res] 


def delete_user_chat(chatname: str):
    with sqlite3.connect('core/db/database.db') as db:
        cursor = db.cursor()
        cursor.execute('''DELETE FROM user_chats WHERE chatname = ?''', (chatname, ))


create_table()