import sqlite3

def create_table():
    conn = sqlite3.connect('data.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message TEXT,
            sentiment REAL,
            risk TEXT
        )
    ''')
    conn.commit()
    conn.close()

def insert_data(message, sentiment, risk):
    conn = sqlite3.connect('data.db')
    c = conn.cursor()
    c.execute(
        "INSERT INTO records (message, sentiment, risk) VALUES (?, ?, ?)",
        (message, sentiment, risk)
    )
    conn.commit()
    conn.close()

def get_data():
    conn = sqlite3.connect('data.db')
    c = conn.cursor()
    c.execute("SELECT sentiment FROM records")
    data = c.fetchall()
    conn.close()
    return [i[0] for i in data]
def get_recent(n=3):
    conn = sqlite3.connect('data.db')
    c = conn.cursor()
    c.execute("SELECT sentiment FROM records ORDER BY id DESC LIMIT ?", (n,))
    data = c.fetchall()
    conn.close()
    return [i[0] for i in data]
def get_all_sentiments():
    conn = sqlite3.connect('data.db')
    c = conn.cursor()
    c.execute("SELECT sentiment FROM records")
    data = c.fetchall()
    conn.close()
    return [i[0] for i in data]