import sqlite3
from config import Config

DB_NAME = Config.DATABASE


def connect():
    return sqlite3.connect(DB_NAME)


def initialize_database():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        period TEXT,
        number INTEGER,
        prediction TEXT,
        result TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS settings(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        refresh_time INTEGER
    )
    """)

    conn.commit()
    conn.close()


def save_history(period, number, prediction, result):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO history(period,number,prediction,result)
        VALUES(?,?,?,?)
        """,
        (period, number, prediction, result)
    )

    conn.commit()
    conn.close()


def get_history(limit=20):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT period,number,prediction,result
        FROM history
        ORDER BY id DESC
        LIMIT ?
        """,
        (limit,)
    )

    data = cursor.fetchall()

    conn.close()

    return data
