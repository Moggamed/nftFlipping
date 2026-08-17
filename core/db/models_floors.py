import sqlite3

def create_table():
    with sqlite3.connect('core/db/database.db') as db:
        cursor = db.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS models_floors(
                       name TEXT,
                       model TEXT,
                       floor REAL)''')
        

def add_model_floor(name: str, model: str, floor: float):
    with sqlite3.connect('core/db/database.db') as db:
        cursor = db.cursor()
        cursor.execute('''INSERT INTO models_floors (name, model, floor) VALUES (?, ?, ?)''',
                       (name.lower(), model.lower(), floor))


def update_model_floor(name: str, model: str, floor: float):
    with sqlite3.connect('core/db/database.db') as db:
        cursor = db.cursor()
        cursor.execute('''UPDATE models_floors SET floor = ? WHERE name = ? AND model = ?''', (
            floor, name.lower(), model.lower()
        ))


def get_model_floor(name: str, model: str):
    with sqlite3.connect('core/db/database.db') as db:
        cursor = db.cursor()
        cursor.execute('''SELECT * FROM models_floors WHERE name = ? AND model = ?''', (name.lower(), model.lower()))
        res = cursor.fetchone()
        return res[2] if res else '-'

create_table()

