import tkinter as tk
from tkinter import ttk
from models import connect
from utils import add_hover_effect
from datetime import datetime

class UserDashboard:

    def __init__(self, root, username, logout_callback):
        self.root=root
        self.username=username
        self.logout_callback=logout_callback

        for w in root.winfo_children():
            w.destroy()

        root.configure(bg="#f4f6f9")

        tk.Label(root,text=f"User Panel - {username}",
                 font=("Arial",16,"bold"),
                 bg="#f4f6f9").pack(pady=10)

        # Treeview
        self.tree=ttk.Treeview(root,
                               columns=("Title","Desc","Due","Status"),
                               show="headings")
        for col in ("Title","Desc","Due","Status"):
            self.tree.heading(col,text=col)
        self.tree.pack(fill="both",expand=True,pady=10)

        tk.Label(root,text="Select a task and click 'Mark Done'", bg="#f4f6f9").pack()

        self.done_btn = tk.Button(root,text="Mark Done", bg="#2ecc71",fg="white", command=self.mark_done)
        self.done_btn.pack(pady=5)
        add_hover_effect(self.done_btn, hover_bg="#58d68d", normal_bg="#2ecc71")

        self.logout_btn = tk.Button(root,text="Logout", bg="#e74c3c",fg="white", command=self.logout_callback)
        self.logout_btn.pack(pady=5)
        add_hover_effect(self.logout_btn, hover_bg="#ec7063", normal_bg="#e74c3c")

        # Hover on rows
        self.tree.bind("<Motion>", self.on_hover)

        self.load_tasks()

    def on_hover(self, event):
        row_id = self.tree.identify_row(event.y)
        for iid in self.tree.get_children():
            self.tree.item(iid, tags=self.tree.item(iid, 'tags'))
        if row_id:
            self.tree.tag_configure("hover", background="#d1ecf1")
            tags = self.tree.item(row_id, 'tags')
            self.tree.item(row_id, tags=tags + ("hover",))

    def load_tasks(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        conn=connect()
        cursor=conn.cursor()
        cursor.execute("SELECT * FROM tasks")
        tasks=cursor.fetchall()
        conn.close()

        today=datetime.today().date()

        for task in tasks:
            task_id,title,desc,due,status,_=task
            due_date=datetime.strptime(due,"%Y-%m-%d").date()

            if status=="done":
                tag="done"
            elif due_date<today:
                tag="late"
            elif due_date==today:
                tag="today"
            else:
                tag="future"

            self.tree.insert("", "end", iid=task_id,
                             values=(title,desc,due,status),
                             tags=(tag,))

        self.tree.tag_configure("late",background="#ffcccc")
        self.tree.tag_configure("today",background="#fff3cd")
        self.tree.tag_configure("future",background="#d4edda")
        self.tree.tag_configure("done",background="#d6d8db")
        self.tree.tag_configure("hover", background="#d1ecf1")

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