import sqlite3

DB_FILE = "test.db"


def create_table():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("""create table if not exists user
                      (
                          id INTEGER PRIMARY KEY AUTOINCREMENT,
                          name TEXT,
                          age INTEGER
                      )""")
    conn.commit()
    conn.close()

def insert_user(user):
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.execute("insert into user (name, age) values (?, ?)",
                     (user.name, user.age))
        user_id = cursor.lastrowid
        return {"id": user_id, "name": user.name, "age": user.age}

def delete_user(id):
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.execute("DELETE FROM user WHERE id = ?", (id,))
        return cursor.rowcount > 0

def get_all_user():
    with sqlite3.connect(DB_FILE) as conn:
        rows = conn.execute("SELECT id, name, age FROM user").fetchall()
        return [{"id": row[0], "name": row[1], "age": row[2]} for row in rows]
