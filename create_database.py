import sqlite3

conn = sqlite3.connect("bank.db")
cursor = conn.cursor()

# Accounts table
cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts(
    account_no TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    pin TEXT NOT NULL,
    balance REAL NOT NULL
)
""")

# Transactions table
cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    account_no TEXT,
    transaction_type TEXT,
    amount REAL,
    date_time TEXT
)
""")

# Sample accounts
cursor.execute("""
INSERT OR IGNORE INTO accounts
VALUES('1001','John','1234',5000)
""")

cursor.execute("""
INSERT OR IGNORE INTO accounts
VALUES('1002','Alice','4321',8000)
""")

conn.commit()
conn.close()

print("Database Created Successfully")