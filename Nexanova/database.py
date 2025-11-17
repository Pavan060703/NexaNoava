import sqlite3

def get_db():
    conn = sqlite3.connect("institute.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS trainer(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        subject TEXT NOT NULL,
        experience INTEGER
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS subject(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        description TEXT
    );
    """)

    conn.commit()
    conn.close()

init_db()
