import requests
import tkinter as tk
from tkinter import ttk

# ================= CURRENCY CONVERTER LOGIC =================


class RealTimeCurrencyConverter:
    def __init__(self, url):
        self.data = requests.get(url).json()
        self.currencies = self.data["rates"]

    def convert(self, from_currency, to_currency, amount):
        if from_currency != "USD":
            amount = amount / self.currencies[from_currency]
        return round(amount * self.currencies[to_currency], 2)


# ================= GUI APPLICATION =================


class App(tk.Tk):
    def __init__(self, converter):
        super().__init__()

        self.converter = converter
        self.title("Currency Converter")
        self.geometry("500x400")
        self.configure(bg="#0F172A")

        # ---------------- Title ----------------
        tk.Label(
            self,
            text="💱 Real-Time Currency Converter",
            font=("Segoe UI", 18, "bold"),
            fg="#38BDF8",
            bg="#0F172A",
        ).pack(pady=20)

        # ---------------- Card Frame ----------------
        card = tk.Frame(self, bg="#1E293B", bd=0)
        card.pack(padx=20, pady=10, fill="both", expand=True)

        # ---------------- Amount Entry ----------------
        tk.Label(
            card,
            text="Amount",
            font=("Segoe UI", 12),
            fg="white",
            bg="#1E293B",
        ).pack(pady=(20, 5))

        self.amount_entry = ttk.Entry(card, font=("Segoe UI", 12), justify="center")
        self.amount_entry.pack(pady=5)

        # ---------------- Currency Selection ----------------
        frame = tk.Frame(card, bg="#1E293B")
        frame.pack(pady=20)

        self.from_var = tk.StringVar(value="INR")
        self.to_var = tk.StringVar(value="USD")

        currencies = list(self.converter.currencies.keys())

        ttk.Combobox(
            frame,
            textvariable=self.from_var,
            values=currencies,
            width=10,
            state="readonly",
        ).grid(row=0, column=0, padx=10)

        tk.Label(
            frame, text="➡️", bg="#1E293B", fg="white", font=("Segoe UI", 14)
        ).grid(row=0, column=1)

        ttk.Combobox(
            frame,
            textvariable=self.to_var,
            values=currencies,
            width=10,
            state="readonly",
        ).grid(row=0, column=2, padx=10)

        # ---------------- Convert Button ----------------
        ttk.Button(card, text="Convert", command=self.perform).pack(pady=15)

        # ---------------- Result ----------------
        self.result_label = tk.Label(
            card,
            text="Converted Amount",
            font=("Segoe UI", 14, "bold"),
            fg="#22C55E",
            bg="#1E293B",
        )
        self.result_label.pack(pady=10)

    def perform(self):
        try:
            amount = float(self.amount_entry.get())
            result = self.converter.convert(
                self.from_var.get(),
                self.to_var.get(),
                amount,
            )
            self.result_label.config(text=f"{result}")
        except:
            self.result_label.config(text="Invalid Input")


# ================= RUN APP =================

if __name__ == "__main__":
    url = "https://api.exchangerate-api.com/v4/latest/USD"
    converter = RealTimeCurrencyConverter(url)
    App(converter).mainloop()
