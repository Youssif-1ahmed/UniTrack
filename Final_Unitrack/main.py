import customtkinter as ctk

from ui.dashboard import dashboard_page
from ui.home import home_page
from ui.login import login_page
from ui.signup import signup_page
from ui.student_form import student_form
from ui.student_table import student_table
from ui.ai import ai_page
from Backend.dashboard import get_dashboard_data
from Backend.database import init_db

app = ctk.CTk()
app.title("UniTrack")
app.geometry("900x600")
app.resizable(True, True)


def clear():
    for widget in app.winfo_children():
        widget.destroy()


def show_login():
    clear()
    login_page(app, show_dashboard, show_signup)


def show_signup():
    clear()
    signup_page(app, show_login)


def show_dashboard():
    global content
    clear()
    content = dashboard_page(
        app, show_login, show_home, show_register, show_students, show_ai
    )
    show_home()


# clear the content area only, the sidebar stays
def clear_content():
    for widget in content.winfo_children():
        widget.destroy()


def show_home():
    clear_content()
    data = get_dashboard_data()

    home_page(
        content,
        total=data["total_students"],
        male=data["male_students"],
        female=data["female_students"],
    )


def show_register():
    clear_content()
    student_form(content)


def show_students():
    clear_content()
    student_table(content)


def show_ai():
    clear_content()
    ai_page(content).pack(fill="both", expand=True)


init_db()
show_login()
app.mainloop()
