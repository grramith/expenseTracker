import sqlite3

DB_NAME = "expenses.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        transaction_id TEXT UNIQUE,
        date TEXT NOT NULL,
        description TEXT,
        category TEXT,
        amount REAL NOT NULL,
        currency TEXT NOT NULL,
        merchant TEXT
    )
    """)
    conn.commit()
    conn.close()


def insert_expense(date, merchant, category, amount, currency):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO expenses (date, merchant, category, amount, currency)
    VALUES (?, ?, ?, ?, ?)
    """, (date, merchant, category, amount, currency))
    conn.commit()
    conn.close()

def get_expenses():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses ORDER BY date DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows


def insert_transaction(tx):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT OR IGNORE INTO expenses
    (transaction_id, date, description, category, amount, currency, merchant)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        tx.get("id"),
        tx.get("created", "").split("T")[0],
        tx.get("description", "Unknown"),
        tx.get("category", "Uncategorized"),
        tx.get("amount", 0) / 100.0,  # Monzo gives pence
        tx.get("currency", "GBP"),
        tx.get("merchant", {}).get("name") if tx.get("merchant") else "N/A"
    ))
    conn.commit()
    conn.close()
