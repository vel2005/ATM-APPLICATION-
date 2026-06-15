import tkinter as tk
from database import statement


class StatementPage:

    def __init__(self, account_no):

        self.window = tk.Toplevel()
        self.window.title("Mini Statement")

        transactions = statement(account_no)

        text_box = tk.Text(
            self.window,
            width=50,
            height=20
        )

        text_box.pack()

        for row in transactions:

            text_box.insert(
                tk.END,
                f"{row[0]} ₹{row[1]}\n{row[2]}\n\n"
            )