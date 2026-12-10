import customtkinter as ctk
from pathlib import Path
from PIL import Image

# Member 2: sidebar + content area


def icon(name, size=20):
    folder = Path(__file__).parent.parent / "assets" / "dashboard icons"
    path = next(folder.rglob(f"{name}.png"))
    return ctk.CTkImage(Image.open(path), size=(size, size))


def dashboard_page(app, go_login, go_home, go_register, go_students, go_ai=None):
    frame = ctk.CTkFrame(app, fg_color="#E3EAF7", corner_radius=0)
    frame.pack(fill="both", expand=True)

    sidebar = ctk.CTkFrame(frame, width=190, fg_color="#0B1F4B", corner_radius=0)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    ctk.CTkLabel(sidebar, text="", image=icon("cap", 60)).pack(pady=(20, 0))
    ctk.CTkLabel(
        sidebar, text="UniTrack", font=("Arial", 22, "bold"), text_color="#FFFFFF"
    ).pack(pady=(0, 25))

    buttons = []

    # highlight the clicked button, then open its page
    def open_page(clicked, command):
        if command is None:  # page not ready yet
            return
        for button in buttons:
            button.configure(fg_color="transparent")
        clicked.configure(fg_color="#0F5FD7")
        command()

    def sidebar_button(text, image_name, command):
        button = ctk.CTkButton(
            sidebar,
            text="  " + text,
            height=38,
            anchor="w",
            image=icon(image_name),
            compound="left",
            font=("Arial", 14),
            fg_color="transparent",
            text_color="#FFFFFF",
            hover_color="#1B3A7A",
            corner_radius=8,
        )
        button.configure(command=lambda: open_page(button, command))
        button.pack(fill="x", padx=12, pady=4)
        buttons.append(button)

    sidebar_button("Home", "home", go_home)
    sidebar_button("Register", "register", go_register)
    sidebar_button("Students", "students", go_students)
    sidebar_button("AI", "ai", go_ai)

    buttons[0].configure(fg_color="#0F5FD7")  # Home is the first page

    # Logout at the bottom, with a line above it
    ctk.CTkButton(
        sidebar,
        text="  Logout",
        image=icon("logout"),
        compound="left",
        height=38,
        anchor="w",
        font=("Arial", 14),
        fg_color="transparent",
        text_color="#FFFFFF",
        hover_color="#1B3A7A",
        command=go_login,
    ).pack(side="bottom", fill="x", padx=12, pady=(8, 15))
    ctk.CTkFrame(sidebar, height=1, fg_color="#2C4577").pack(
        side="bottom", fill="x", padx=12
    )

    content = ctk.CTkFrame(frame, fg_color="#E3EAF7", corner_radius=0)
    content.pack(side="left", fill="both", expand=True, padx=20, pady=15)

    return content
