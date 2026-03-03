from datetime import datetime
from tkinter import messagebox

def validate_date(date_text):
    try:
        due_date = datetime.strptime(date_text, "%Y-%m-%d").date()
    except ValueError:
        messagebox.showerror("Invalid Date",
                             "Format must be YYYY-MM-DD")
        return None

    if due_date < datetime.today().date():
        messagebox.showerror("Invalid Date",
                             "Date cannot be in the past")
        return None

    return due_date

# Hover effect for buttons
def add_hover_effect(button, hover_bg, normal_bg):
    def on_enter(e):
        button['background'] = hover_bg
    def on_leave(e):
        button['background'] = normal_bg
    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)