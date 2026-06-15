import tkinter as tk
from tkinter import messagebox
from database import login


class LoginPage:

    def __init__(self):

        self.root = tk.Tk()
        self.root.title("ATM Login")
        self.root.geometry("300x250")

        tk.Label(self.root, text="Account Number").pack(pady=10)

        self.acc_entry = tk.Entry(self.root)
        self.acc_entry.pack()

        tk.Label(self.root, text="PIN").pack(pady=10)

        self.pin_entry = tk.Entry(self.root, show="*")
        self.pin_entry.pack()

        tk.Button(
            self.root,
            text="Login",
            command=self.check_login
        ).pack(pady=20)

        self.root.mainloop()

    def check_login(self):

        account_no = self.acc_entry.get()
        pin = self.pin_entry.get()

        user = login(account_no, pin)

        if user:

            self.root.destroy()

            from gui.menu_page import MenuPage

            MenuPage(account_no)

        else:

            messagebox.showerror(
                "Error",
                "Invalid Account Number or PIN"
            )