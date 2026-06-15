import tkinter as tk
from tkinter import messagebox
from database import deposit


class DepositPage:

    def __init__(self, account_no):

        self.account_no = account_no

        self.window = tk.Toplevel()
        self.window.title("Deposit")

        tk.Label(
            self.window,
            text="Enter Amount"
        ).pack(pady=10)

        self.amount_entry = tk.Entry(self.window)
        self.amount_entry.pack()

        tk.Button(
            self.window,
            text="Deposit",
            command=self.deposit_money
        ).pack(pady=20)

    def deposit_money(self):

        amount = float(self.amount_entry.get())

        deposit(self.account_no, amount)

        messagebox.showinfo(
            "Success",
            "Money Deposited Successfully"
        )

        self.window.destroy()