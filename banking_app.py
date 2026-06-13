import tkinter as tk
from tkinter import messagebox
import json
import os

DATA_FILE = "data.json"


class BankingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Banking System")
        self.root.geometry("500x450")
        self.root.resizable(False, False)

        self.balance = self.load_balance()

        title = tk.Label(
            root,
            text="🏦 Smart Banking System",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=20)

        self.balance_label = tk.Label(
            root,
            text=f"Balance: ₹{self.balance:.2f}",
            font=("Arial", 18)
        )
        self.balance_label.pack(pady=20)

        self.amount_entry = tk.Entry(
            root,
            font=("Arial", 16),
            justify="center"
        )
        self.amount_entry.pack(pady=10)

        deposit_btn = tk.Button(
            root,
            text="Deposit",
            font=("Arial", 14),
            width=15,
            command=self.deposit
        )
        deposit_btn.pack(pady=10)

        withdraw_btn = tk.Button(
            root,
            text="Withdraw",
            font=("Arial", 14),
            width=15,
            command=self.withdraw
        )
        withdraw_btn.pack(pady=10)

        exit_btn = tk.Button(
            root,
            text="Exit",
            font=("Arial", 14),
            width=15,
            command=root.quit
        )
        exit_btn.pack(pady=10)

    def load_balance(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as file:
                data = json.load(file)
                return data.get("balance", 1000)
        return 1000

    def save_balance(self):
        with open(DATA_FILE, "w") as file:
            json.dump({"balance": self.balance}, file)

    def update_balance(self):
        self.balance_label.config(
            text=f"Balance: ₹{self.balance:.2f}"
        )
        self.save_balance()

    def deposit(self):
        try:
            amount = float(self.amount_entry.get())

            if amount <= 0:
                raise ValueError

            self.balance += amount
            self.update_balance()

            self.amount_entry.delete(0, tk.END)

            messagebox.showinfo(
                "Success",
                f"₹{amount:.2f} deposited successfully!"
            )

        except:
            messagebox.showerror(
                "Error",
                "Enter a valid amount."
            )

    def withdraw(self):
        try:
            amount = float(self.amount_entry.get())

            if amount <= 0:
                raise ValueError

            if amount > self.balance:
                messagebox.showerror(
                    "Error",
                    "Insufficient Balance!"
                )
                return

            self.balance -= amount
            self.update_balance()

            self.amount_entry.delete(0, tk.END)

            messagebox.showinfo(
                "Success",
                f"₹{amount:.2f} withdrawn successfully!"
            )

        except:
            messagebox.showerror(
                "Error",
                "Enter a valid amount."
            )


root = tk.Tk()
app = BankingApp(root)
root.mainloop()