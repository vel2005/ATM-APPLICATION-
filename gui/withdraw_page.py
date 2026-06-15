import tkinter as tk
from tkinter import messagebox
from database import withdraw


class WithdrawPage:

    def __init__(self, account_no):

        self.account_no = account_no

        self.window = tk.Toplevel()
        self.window.title("Withdraw")

        tk.Label(
            self.window,
            text="Enter Amount"
        ).pack(pady=10)

        self.amount_entry = tk.Entry(self.window)
        self.amount_entry.pack()

        tk.Button(
            self.window,
            text="Withdraw",
            command=self.withdraw_money
        ).pack(pady=20)

    def withdraw_money(self):

        amount = float(self.amount_entry.get())

        success = withdraw(
            self.account_no,
            amount
        )

        if success:

            messagebox.showinfo(
                "Success",
                "Withdrawal Successful"
            )

            self.window.destroy()

        else:

            messagebox.showerror(
                "Error",
                "Insufficient Balance"
            )