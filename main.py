import tkinter as tk
from models import setup_database
from login_module import login_screen
from admin_dashboard import AdminDashboard
from user_dashboard import UserDashboard

setup_database()

root = tk.Tk()
root.title("Professional Task Manager")
root.geometry("1000x650")

def open_dashboard(username, role):
    if role=="admin":
        AdminDashboard(root,username,
                       logout_callback=lambda:
                       login_screen(root,open_dashboard))
    else:
        UserDashboard(root,username,
                      logout_callback=lambda:
                      login_screen(root,open_dashboard))

login_screen(root,open_dashboard)

root.mainloop()