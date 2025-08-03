import sqlite3

DB_NAME = "translator.db"

def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                lang TEXT NOT NULL
            )
        ''')
        conn.commit()

def set_user_lang(user_id, lang):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("REPLACE INTO users (user_id, lang) VALUES (?, ?)", (user_id, lang))
        conn.commit()

def get_user_lang(user_id):
    with sqlite3.connect(DB_NAME) as conn:
        cur = conn.execute("SELECT lang FROM users WHERE user_id = ?", (user_id,))
        row = cur.fetchone()
        return row[0] if row else "en"  # за замовчуванням — англійська
