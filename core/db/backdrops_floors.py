import sqlite3

def create_table():
    with sqlite3.connect('core/db/database.db') as db:
        cursor = db.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS backdrops_floors(
                       name TEXT,
                       backdrop TEXT,
                       floor REAL)''')


def add_backdrop_floor(name, backdrop, floor):
    with sqlite3.connect('core/db/database.db') as db:
        cursor = db.cursor()
        cursor.execute('''INSERT INTO backdrops_floors (name, backdrop, floor) VALUES (?, ?, ?)''',
                       (name.lower(), backdrop, floor))


def update_backdrop_floor(name, backdrop, floor):
    with sqlite3.connect('core/db/database.db') as db:
        cursor = db.cursor()
        cursor.execute('''UPDATE backdrops_floors SET floor = ? WHERE name = ? AND backdrop = ?''', (
            floor, name.lower(), backdrop
        ))


def get_backdrop_floor(name, backdrop):
    with sqlite3.connect('core/db/database.db') as db:
        cursor = db.cursor()
        cursor.execute('''SELECT * FROM backdrops_floors WHERE name = ? AND backdrop = ?''', (name.lower(), backdrop))
        return cursor.fetchone()[2]


create_table()