import sqlite3
from datetime import datetime

DB_NAME = "task_manager.db"

def connect():
    return sqlite3.connect(DB_NAME)

def setup_database():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        role TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        description TEXT,
        due_date TEXT,
        status TEXT DEFAULT 'pending',
        created_at TEXT
    )
    """)

    try:
        cursor.execute("INSERT INTO users VALUES(NULL,'admin','1234','admin')")
        cursor.execute("INSERT INTO users VALUES(NULL,'user','1234','user')")
    except:
        pass

    conn.commit()
    conn.close()