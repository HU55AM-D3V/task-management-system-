import tkinter as tk
from datetime import datetime

def open_calendar(entry):

    top = tk.Toplevel()
    top.title("Select Date")
    top.geometry("250x150")

    today = datetime.today()

    year = tk.Entry(top)
    year.insert(0, today.year)
    year.pack(pady=2)

    month = tk.Entry(top)
    month.insert(0, today.month)
    month.pack(pady=2)

    day = tk.Entry(top)
    day.insert(0, today.day)
    day.pack(pady=2)

    def set_date():
        date_str = f"{year.get()}-{int(month.get()):02d}-{int(day.get()):02d}"
        entry.delete(0, tk.END)
        entry.insert(0, date_str)
        top.destroy()

    tk.Button(top, text="Set Date", command=set_date).pack(pady=10)