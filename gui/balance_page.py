import tkinter as tk
from database import get_balance


class BalancePage:

    def __init__(self, account_no):

        self.window = tk.Toplevel()

        balance = get_balance(account_no)

        tk.Label(
            self.window,
            text=f"Current Balance = ₹{balance}",
            font=("Arial", 15)
        ).pack(padx=20, pady=20)