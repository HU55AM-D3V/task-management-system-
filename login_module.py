import tkinter as tk
from tkinter import messagebox
from models import connect

def login_screen(root, on_success):

    for w in root.winfo_children():
        w.destroy()

    root.configure(bg="#f4f6f9")

    frame = tk.Frame(root, bg="#f4f6f9")
    frame.pack(expand=True)

    tk.Label(frame, text="Task Manager",
             font=("Arial", 22, "bold"),
             bg="#f4f6f9", fg="#2c3e50").pack(pady=20)

    tk.Label(frame, text="Username", bg="#f4f6f9").pack()
    username = tk.Entry(frame)
    username.pack(pady=5)

    tk.Label(frame, text="Password", bg="#f4f6f9").pack()
    password = tk.Entry(frame, show="*")
    password.pack(pady=5)

    def login():
        conn = connect()
        cursor = conn.cursor()
        cursor.execute("SELECT role FROM users WHERE username=? AND password=?",
                       (username.get(), password.get()))
        result = cursor.fetchone()
        conn.close()

        if result:
            on_success(username.get(), result[0])
        else:
            messagebox.showerror("Error", "Invalid credentials")

    tk.Button(frame, text="Login",
              bg="#3498db", fg="white",
              width=20, command=login).pack(pady=20)