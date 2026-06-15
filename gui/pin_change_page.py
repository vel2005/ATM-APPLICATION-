import tkinter as tk
from tkinter import messagebox
from database import change_pin


class PinPage:

    def __init__(self, account_no):

        self.account_no = account_no

        self.window = tk.Toplevel()
        self.window.title("Change PIN")

        tk.Label(
            self.window,
            text="New PIN"
        ).pack(pady=10)

        self.pin_entry = tk.Entry(
            self.window,
            show="*"
        )

        self.pin_entry.pack()

        tk.Button(
            self.window,
            text="Update",
            command=self.update_pin
        ).pack(pady=20)

    def update_pin(self):

        new_pin = self.pin_entry.get()

        change_pin(
            self.account_no,
            new_pin
        )

        messagebox.showinfo(
            "Success",
            "PIN Changed Successfully"
        )

        self.window.destroy()