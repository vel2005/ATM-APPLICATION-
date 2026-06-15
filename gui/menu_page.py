import tkinter as tk


class MenuPage:

    def __init__(self, account_no):

        self.account_no = account_no

        self.root = tk.Tk()
        self.root.title("Main Menu")
        self.root.geometry("300x450")

        tk.Button(
            self.root,
            text="Check Balance",
            width=20,
            command=self.balance_page
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="Deposit",
            width=20,
            command=self.deposit_page
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="Withdraw",
            width=20,
            command=self.withdraw_page
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="Mini Statement",
            width=20,
            command=self.statement_page
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="Change PIN",
            width=20,
            command=self.pin_page
        ).pack(pady=10)

        self.root.mainloop()

    def balance_page(self):

        from gui.balance_page import BalancePage

        BalancePage(self.account_no)

    def deposit_page(self):

        from gui.deposit_page import DepositPage

        DepositPage(self.account_no)

    def withdraw_page(self):

        from gui.withdraw_page import WithdrawPage

        WithdrawPage(self.account_no)

    def statement_page(self):

        from gui.statement_page import StatementPage

        StatementPage(self.account_no)

    def pin_page(self):

        from gui.pin_change_page import PinPage

        PinPage(self.account_no)