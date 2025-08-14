import sqlite3

def get_connection():
    conn = sqlite3.connect("tasks.db")
    return conn

def initialize_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            due_date TEXT,
            status TEXT DEFAULT '未完成',
            priority TEXT DEFAULT '普通'
        )
    """)
    conn.commit()
    conn.close()