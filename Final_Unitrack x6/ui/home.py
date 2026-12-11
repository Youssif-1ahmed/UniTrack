import customtkinter as ctk
from pathlib import Path
from PIL import Image


def icon(name, size=20):
    folder = Path(__file__).parent.parent / "assets" / "dashboard icons"
    path = next(folder.rglob(f"{name}.png"))
    return ctk.CTkImage(Image.open(path), size=(size, size))


def stat_card(parent, col, image_name, value, title):
    card = ctk.CTkFrame(parent, fg_color="#FFFFFF", corner_radius=10,
                        border_width=1, border_color="#C9D6F0")
    card.grid(row=0, column=col, padx=6, sticky="nsew")
    parent.grid_columnconfigure(col, weight=1)
    ctk.CTkLabel(card, text="", image=icon(image_name, 34)).pack(pady=(10, 0))
    ctk.CTkLabel(card, text=value, font=("Arial", 22, "bold"),
                 text_color="#0B1F4D").pack()
    ctk.CTkLabel(card, text=title, font=("Arial", 12),
                 text_color="#555555").pack(pady=(0, 10))


def draw_home(content, total):
    ctk.CTkLabel(content, text="Dashboard", font=("Arial", 24, "bold"),
                 text_color="#0B1F4D").pack(anchor="w")
    ctk.CTkLabel(content, text="Overview of your students",
                 text_color="#555555").pack(anchor="w", pady=(0, 10))

    cards = ctk.CTkFrame(content, fg_color="transparent")
    cards.pack(fill="x")
    stat_card(cards, 0, "students", str(total), "Total Students")
    stat_card(cards, 1, "plus", "25", "This Month")
    stat_card(cards, 2, "chart", "95%", "Attendance Rate")

    box = ctk.CTkFrame(content, fg_color="#FFFFFF", corner_radius=10)
    box.pack(fill="both", expand=True, padx=6, pady=12)
    ctk.CTkLabel(box, text="Students Overview", font=("Arial", 15, "bold"),
                 text_color="#0B1F4D").pack(anchor="w", padx=12, pady=8)
    chart = ctk.CTkFrame(box, fg_color="transparent")
    chart.pack(expand=True)
    data = [("Jan", 70), ("Feb", 90), ("Mar", 105), ("Apr", 115), ("May", 140)]
    for i, (month, h) in enumerate(data):
        ctk.CTkFrame(chart, width=35, height=h, corner_radius=2,
                     fg_color="#2F6BE0").grid(row=0, column=i, padx=14, sticky="s")
        ctk.CTkLabel(chart, text=month, text_color="#555555").grid(row=1, column=i)


def home_page(parent):
    draw_home(parent, 0)