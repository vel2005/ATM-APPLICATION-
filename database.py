import sqlite3
from datetime import datetime

def connect():
    return sqlite3.connect("bank.db")


def login(account_no, pin):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM accounts WHERE account_no=? AND pin=?",
        (account_no, pin)
    )

    user = cursor.fetchone()
    conn.close()

    return user


def get_balance(account_no):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT balance FROM accounts WHERE account_no=?",
        (account_no,)
    )

    balance = cursor.fetchone()[0]

    conn.close()

    return balance


def deposit(account_no, amount):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE accounts SET balance=balance+? WHERE account_no=?",
        (amount, account_no)
    )

    cursor.execute(
        """
        INSERT INTO transactions(account_no,transaction_type,amount,date_time)
        VALUES(?,?,?,?)
        """,
        (
            account_no,
            "Deposit",
            amount,
            datetime.now()
        )
    )

    conn.commit()
    conn.close()


def withdraw(account_no, amount):

    balance = get_balance(account_no)

    if amount > balance:
        return False

    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE accounts SET balance=balance-? WHERE account_no=?",
        (amount, account_no)
    )

    cursor.execute(
        """
        INSERT INTO transactions(account_no,transaction_type,amount,date_time)
        VALUES(?,?,?,?)
        """,
        (
            account_no,
            "Withdraw",
            amount,
            datetime.now()
        )
    )

    conn.commit()
    conn.close()

    return True


def statement(account_no):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT transaction_type,
               amount,
               date_time
        FROM transactions
        WHERE account_no=?
        ORDER BY id DESC
        """,
        (account_no,)
    )

    rows = cursor.fetchall()

    conn.close()

    return rows


def change_pin(account_no, new_pin):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE accounts SET pin=? WHERE account_no=?",
        (new_pin, account_no)
    )

    conn.commit()
    conn.close()