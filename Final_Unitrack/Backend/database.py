import sqlite3
import os
import sys
import shutil

if getattr(sys, "frozen", False):

    APP_DATA = os.getenv("LOCALAPPDATA")
    DB_FOLDER = os.path.join(APP_DATA, "UniTrack")

    os.makedirs(DB_FOLDER, exist_ok=True)

    DB_PATH = os.path.join(DB_FOLDER, "student_management.db")

    if not os.path.exists(DB_PATH):
        source_db = os.path.join(sys._MEIPASS, "Backend", "student_management.db")
        shutil.copy2(source_db, DB_PATH)

else:

    DB_PATH = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "student_management.db"
    )


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()

    schema_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "schema.sql")

    with open(schema_path, "r", encoding="utf-8") as file:
        sql_script = file.read()

    conn.executescript(sql_script)
    conn.commit()
    close_connection(conn)


def close_connection(conn):
    conn.close()
