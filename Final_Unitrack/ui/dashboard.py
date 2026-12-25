import customtkinter as ctk
from pathlib import Path
from PIL import Image


# Dashboard icons
def icon(name, size=20):
    path = Path(__file__).parent.parent / "assets" / "dashboard icons" / f"{name}.png"

    if not path.exists():
        return None

    return ctk.CTkImage(light_image=Image.open(path), size=(size, size))


def dashboard_page(app, go_login, go_home, go_register, go_students, go_ai=None):

    # Main dashboard frame
    frame = ctk.CTkFrame(app, fg_color="#EAF1FC", corner_radius=0)
    frame.pack(fill="both", expand=True)

    # Sidebar
    sidebar = ctk.CTkFrame(frame, width=200, fg_color="#0B1F4B", corner_radius=0)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    # Logo
    ctk.CTkLabel(sidebar, text="", image=icon("cap", 70)).pack(pady=(25, 0))

    ctk.CTkLabel(
        sidebar, text="UniTrack", font=("Arial", 26, "bold"), text_color="white"
    ).pack(pady=(0, 30))

    buttons = []

    # Open selected page
    def open_page(clicked, command):
        if command is None:
            return

        for button in buttons:
            button.configure(fg_color="transparent")

        clicked.configure(fg_color="#1769FF")
        command()

    # Create sidebar button
    def sidebar_button(text, image_name):
        return ctk.CTkButton(
            sidebar,
            text="   " + text,
            image=icon(image_name, 24),
            compound="left",
            anchor="w",
            height=45,
            corner_radius=10,
            font=("Arial", 15),
            fg_color="transparent",
            text_color="white",
            hover_color="#1B3A7A",
        )

    # Navigation buttons
    pages = [
        ("Home", "home", go_home),
        ("Register", "register", go_register),
        ("Students", "students", go_students),
        ("AI", "ai", go_ai),
    ]

    for text, image_name, command in pages:
        button = sidebar_button(text, image_name)
        button.configure(command=lambda b=button, c=command: open_page(b, c))
        button.pack(fill="x", padx=12, pady=4)
        buttons.append(button)

    # Home selected by default
    buttons[0].configure(fg_color="#1769FF")

    # Logout button
    logout_button = sidebar_button("Logout", "logout")
    logout_button.configure(command=go_login)
    logout_button.pack(side="bottom", fill="x", padx=12, pady=(10, 20))

    # Separator
    ctk.CTkFrame(sidebar, height=1, fg_color="#2C4577").pack(
        side="bottom", fill="x", padx=12
    )

    # Content area
    content = ctk.CTkFrame(frame, fg_color="#EAF1FC", corner_radius=0)
    content.pack(side="left", fill="both", expand=True)

    return content
