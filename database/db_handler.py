import sqlite3

DB_NAME = "alerts.db"

def create_table():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            log TEXT,
            severity TEXT,
            category TEXT,
            count INTEGER,
            anomaly TEXT
        )
    """)

    conn.commit()
    conn.close()


def insert_alert(alert):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO alerts (
            log,
            severity,
            category,
            count,
            anomaly
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        alert["log"],
        alert["severity"],
        alert["category"],
        alert["count"],
        alert["anomaly"]
    ))

    conn.commit()
    conn.close()