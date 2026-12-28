
import sqlite3
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "fruit_history.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            image_path TEXT NOT NULL,
            prediction TEXT NOT NULL,
            confidence REAL,
            created_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def save_detection(username, image_path, prediction, confidence):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO detections
        (username, image_path, prediction, confidence, created_at)
        VALUES (?, ?, ?, ?, ?)
    """, (
        username,
        image_path,
        prediction,
        confidence,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def get_stats(username):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            SUM(CASE WHEN prediction = 'Fresh' THEN 1 ELSE 0 END),
            SUM(CASE WHEN prediction = 'Rotten' THEN 1 ELSE 0 END)
        FROM detections
        WHERE username = ?
    """, (username,))

    result = cursor.fetchone()
    conn.close()

    return tuple(value or 0 for value in result)


def get_recent_detections(username, limit=10):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT image_path, prediction, confidence, created_at
        FROM detections
        WHERE username = ?
        ORDER BY id DESC
        LIMIT ?
    """, (username, limit))

    records = cursor.fetchall()
    conn.close()

    return records
