import tkinter as tk
from tkinter import ttk
from models import connect
from utils import validate_date, add_hover_effect
from calendar_popup import open_calendar
from datetime import datetime

class AdminDashboard:

    def __init__(self, root, username, logout_callback):
        self.root = root
        self.username = username
        self.logout_callback = logout_callback

        for w in root.winfo_children():
            w.destroy()

        root.configure(bg="#f4f6f9")

        self.build_ui()
        self.load_tasks()

    def build_ui(self):
        tk.Label(self.root,
                 text=f"Admin Panel - {self.username}",
                 font=("Arial", 16, "bold"),
                 bg="#f4f6f9").pack(pady=10)

        top = tk.Frame(self.root, bg="#f4f6f9")
        top.pack(pady=10)

        # Labels لكل حقل
        tk.Label(top, text="Title:", bg="#f4f6f9").grid(row=0, column=0, sticky="w")
        self.title_entry = tk.Entry(top, width=20)
        self.title_entry.grid(row=0, column=1, padx=5)

        tk.Label(top, text="Description:", bg="#f4f6f9").grid(row=0, column=2, sticky="w")
        self.desc_entry = tk.Entry(top, width=20)
        self.desc_entry.grid(row=0, column=3, padx=5)

        tk.Label(top, text="Due Date:", bg="#f4f6f9").grid(row=0, column=4, sticky="w")
        self.date_entry = tk.Entry(top, width=15)
        self.date_entry.grid(row=0, column=5, padx=5)

        tk.Button(top, text="📅", command=lambda: open_calendar(self.date_entry)).grid(row=0, column=6, padx=5)

        # Buttons
        self.add_btn = tk.Button(top, text="Add", bg="#3498db", fg="white", command=self.add_task)
        self.add_btn.grid(row=0, column=7, padx=5)
        add_hover_effect(self.add_btn, hover_bg="#5dade2", normal_bg="#3498db")

        self.update_btn = tk.Button(top, text="Update", bg="#9b59b6", fg="white", command=self.update_task)
        self.update_btn.grid(row=0, column=8, padx=5)
        add_hover_effect(self.update_btn, hover_bg="#af7ac5", normal_bg="#9b59b6")

        self.delete_btn = tk.Button(top, text="Delete", bg="#e67e22", fg="white", command=self.delete_task)
        self.delete_btn.grid(row=0, column=9, padx=5)
        add_hover_effect(self.delete_btn, hover_bg="#eb984e", normal_bg="#e67e22")

        self.search = tk.Entry(self.root)
        self.search.pack(pady=5)
        self.search.bind("<KeyRelease>", lambda e: self.load_tasks())

        self.counter = tk.Label(self.root, bg="#f4f6f9")
        self.counter.pack()

        self.tree = ttk.Treeview(self.root,
                                 columns=("Title","Desc","Due","Status"),
                                 show="headings")
        for col in ("Title","Desc","Due","Status"):
            self.tree.heading(col,text=col)
        self.tree.pack(fill="both", expand=True)

        self.mark_done_btn = tk.Button(self.root,text="Mark Done", bg="#2ecc71", fg="white", command=self.mark_done)
        self.mark_done_btn.pack(pady=5)
        add_hover_effect(self.mark_done_btn, hover_bg="#58d68d", normal_bg="#2ecc71")

        self.logout_btn = tk.Button(self.root,text="Logout", bg="#e74c3c", fg="white", command=self.logout_callback)
        self.logout_btn.pack(pady=5)
        add_hover_effect(self.logout_btn, hover_bg="#ec7063", normal_bg="#e74c3c")

        # Bind hover effect on treeview rows
        self.tree.bind("<Motion>", self.on_hover)

    def on_hover(self, event):
        row_id = self.tree.identify_row(event.y)
        for iid in self.tree.get_children():
            self.tree.item(iid, tags=self.tree.item(iid, 'tags'))
        if row_id:
            self.tree.tag_configure("hover", background="#d1ecf1")
            tags = self.tree.item(row_id, 'tags')
            self.tree.item(row_id, tags=tags + ("hover",))

    def add_task(self):
        valid = validate_date(self.date_entry.get())
        if not valid:
            return

        conn = connect()
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO tasks(title,description,due_date,status,created_at)
        VALUES(?,?,?,?,?)
        """,(self.title_entry.get(),
             self.desc_entry.get(),
             self.date_entry.get(),
             "pending",
             datetime.now().strftime("%Y-%m-%d %H:%M")))
        conn.commit()
        conn.close()
        self.load_tasks()

    def load_tasks(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        conn = connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tasks")
        tasks = cursor.fetchall()
        conn.close()

        today = datetime.today().date()
        count = 0

        for task in tasks:
            task_id,title,desc,due,status,_ = task

            if self.search.get().lower() not in title.lower():
                continue

            due_date = datetime.strptime(due,"%Y-%m-%d").date()

            if status == "done":
                tag="done"
            elif due_date < today:
                tag="late"
            elif due_date == today:
                tag="today"
            else:
                tag="future"

            self.tree.insert("", "end", iid=task_id,
                             values=(title,desc,due,status),
                             tags=(tag,))
            count+=1

        self.counter.config(text=f"Total Tasks: {count}")

        self.tree.tag_configure("late",background="#ffcccc")
        self.tree.tag_configure("today",background="#fff3cd")
        self.tree.tag_configure("future",background="#d4edda")
        self.tree.tag_configure("done",background="#d6d8db")
        self.tree.tag_configure("hover", background="#d1ecf1")

    def delete_task(self):
        selected=self.tree.selection()
        if not selected:
            return
        conn=connect()
        cursor=conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id=?",(selected[0],))
        conn.commit()
        conn.close()
        self.load_tasks()

    def update_task(self):
        selected=self.tree.selection()
        if not selected:
            return

        valid=validate_date(self.date_entry.get())
        if not valid:
            return

        conn=connect()
        cursor=conn.cursor()
        cursor.execute("""
        UPDATE tasks
        SET title=?,description=?,due_date=?
        WHERE id=?
        """,(self.title_entry.get(),
             self.desc_entry.get(),
             self.date_entry.get(),
             selected[0]))
        conn.commit()
        conn.close()
        self.load_tasks()

    def mark_done(self):
        selected=self.tree.selection()
        if not selected:
            return
        conn=connect()
        cursor=conn.cursor()
        cursor.execute("UPDATE tasks SET status='done' WHERE id=?",(selected[0],))
        conn.commit()
        conn.close()
        self.load_tasks()
