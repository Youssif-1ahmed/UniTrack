

import customtkinter as ctk
from pathlib import Path
from PIL import Image, ImageDraw


# Images folder
ASSETS = Path(__file__).parent.parent / "assets"


# Load and prepare images
def load_image(path, size, circle=False):

    file = ASSETS / path

    if not file.exists():
        print(f"Image not found: {file}")
        return None

    image = Image.open(file).convert("RGBA")
    image = image.resize(size)

    # Make image circular
    if circle:
        mask = Image.new("L", size, 0)

        ImageDraw.Draw(mask).ellipse(
            (0, 0, size[0] - 1, size[1] - 1),
            fill=255
        )

        image.putalpha(mask)

    return ctk.CTkImage(
        light_image=image,
        dark_image=image,
        size=size
    )


# Create statistics card
def create_stat_card(parent, title, value, bg, border,
                     image_path, symbol="", circle=False):

    card = ctk.CTkFrame(
        parent,
        fg_color=bg,
        corner_radius=18,
        border_width=1,
        border_color=border,
        height=105
    )

    card.pack(fill="x", padx=20, pady=7)
    card.pack_propagate(False)

    # Student image
    icon = load_image(image_path, (58, 58), circle)

    if icon:
        card._icon = icon

        ctk.CTkLabel(
            card,
            text="",
            image=icon
        ).pack(side="left", padx=18)

    # Vertical line
    ctk.CTkFrame(
        card,
        width=2,
        height=60,
        fg_color=border
    ).pack(side="left", padx=5)

    # Title and value
    text_frame = ctk.CTkFrame(
        card,
        fg_color="transparent"
    )

    text_frame.pack(side="left", padx=15)

    ctk.CTkLabel(
        text_frame,
        text=title,
        font=("Arial", 17, "bold"),
        text_color="#122A6B"
    ).pack(anchor="w")

    ctk.CTkLabel(
        text_frame,
        text=str(value),
        font=("Arial", 30, "bold"),
        text_color="#0B1F4D"
    ).pack(anchor="w")

    # Male or female symbol
    if symbol:
        ctk.CTkLabel(
            card,
            text=symbol,
            font=("Segoe UI Symbol", 45, "bold"),
            text_color=border
        ).pack(side="right", padx=25)


# Home page
def home_page(parent, total=0, male=0, female=0):

    page = ctk.CTkFrame(
        parent,
        fg_color="#EAF1FC",
        corner_radius=0
    )

    page.pack(fill="both", expand=True)

    # Header
    header = ctk.CTkFrame(
        page,
        fg_color="transparent"
    )

    header.pack(fill="x", padx=25, pady=(20, 15))

    # Graduation cap
    cap = load_image("images/graduate.png", (65, 65))

    if cap:
        header._cap = cap

        ctk.CTkLabel(
            header,
            text="",
            image=cap
        ).pack(side="right")

    # Page title
    title_frame = ctk.CTkFrame(
        header,
        fg_color="transparent"
    )

    title_frame.pack(side="left")

    ctk.CTkLabel(
        title_frame,
        text="Dashboard",
        font=("Arial", 30, "bold"),
        text_color="#0B1F4D"
    ).pack(anchor="w")

    ctk.CTkLabel(
        title_frame,
        text="Overview of your students",
        font=("Arial", 14),
        text_color="#34467A"
    ).pack(anchor="w")

    # Total Students
    create_stat_card(
        page,
        "Total Students",
        total,
        "#DCE9FF",
        "#8FB6F5",
        "dashboard icons/students.png"
    )

    # Male Students
    create_stat_card(
        page,
        "Male Students",
        male,
        "#DEF8EA",
        "#6FCBA5",
        "images/male.png",
        "♂",
        circle=True
    )

    # Female Students
    create_stat_card(
        page,
        "Female Students",
        female,
        "#EEE2FF",
        "#A98BEA",
        "images/female.png",
        "♀",
        circle=True
    )

    # Welcome section
    welcome = ctk.CTkFrame(
        page,
        fg_color="#DDEAFF",
        corner_radius=18,
        border_width=1,
        border_color="#B7CFFA"
    )

    welcome.pack(fill="x", padx=20, pady=15)

    ctk.CTkLabel(
        welcome,
        text="Welcome to UniTrack!",
        font=("Arial", 17, "bold"),
        text_color="#122A6B"
    ).pack(anchor="w", padx=20, pady=(12, 3))

    ctk.CTkLabel(
        welcome,
        text="Manage your students and track their information easily.",
        font=("Arial", 12),
        text_color="#34467A",
        wraplength=500
    ).pack(anchor="w", padx=20, pady=(0, 12))

    return page
