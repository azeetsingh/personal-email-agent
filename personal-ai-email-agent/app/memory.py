import sqlite3

DB_PATH = "data/email_memory.db"


def create_database():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS preferences (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            preference_key TEXT UNIQUE,
            preference_value TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS email_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender TEXT,
            subject TEXT,
            category TEXT,
            ai_summary TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_preference(key, value):

    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        INSERT INTO preferences (preference_key, preference_value)
        VALUES (?, ?)
        ON CONFLICT(preference_key)
        DO UPDATE SET preference_value = excluded.preference_value
    """, (key, value))

    conn.commit()
    conn.close()


def get_preferences():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("SELECT preference_key, preference_value FROM preferences")

    preferences = dict(cursor.fetchall())

    conn.close()

    return preferences


def save_email_history(sender, subject, category, summary):

    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        INSERT INTO email_history
        (sender, subject, category, ai_summary)
        VALUES (?, ?, ?, ?)
    """, (sender, subject, category, summary))

    conn.commit()
    conn.close()


if __name__ == "__main__":

    create_database()

    save_preference("language", "English")
    save_preference("tone", "Professional")
    save_preference("reply_length", "Short")
    save_preference("signature", "Regards")

    print("Personal memory created!")

    print(get_preferences())