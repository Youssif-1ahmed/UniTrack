import customtkinter as ctk
import threading
from ai_ollama import Ollama

NAVY = "#0b1f4d"
BLUE = "#1f6feb"
PURPLE = "#5b21b6"
GRAY = "#eef2f9"


def text(parent, words, color=NAVY, size=13, bold="normal"):
    return ctk.CTkLabel(
        parent, text=words, text_color=color, font=("Segoe UI", size, bold)
    )


def card(parent):
    return ctk.CTkFrame(parent, fg_color="white", corner_radius=12)


def chart(parent):
    text(parent, "Attendance Forecast", size=15, bold="bold").pack(
        anchor="w", padx=16, pady=(10, 0)
    )

    bars = ctk.CTkFrame(parent, fg_color="white")
    bars.pack(anchor="w", padx=16, pady=10)

    data = [
        ("Jan", 70),
        ("Feb", 85),
        ("Mar", 65),
        ("Apr", 75),
        ("May", 95),
        ("Jun (AI)", 75),
    ]

    for column, (month, height) in enumerate(data):
        color = "#c4b5fd" if "AI" in month else BLUE

        ctk.CTkFrame(
            bars, width=30, height=height, fg_color=color, corner_radius=2
        ).grid(row=0, column=column, padx=8, sticky="s")

        text(bars, month, size=11).grid(row=1, column=column)


def predictions(parent):
    text(parent, "AI Predictions", size=15, bold="bold").pack(
        anchor="w", padx=16, pady=(10, 4)
    )

    data = [
        ("Ahmed", "Needs follow-up", "#b45309"),
        ("[Student name]", "Stable, excellent", "#15803d"),
        ("[Student name]", "Needs follow-up", "#b45309"),
    ]

    for name, status, color in data:
        row = ctk.CTkFrame(parent, fg_color=GRAY)
        row.pack(fill="x", padx=14, pady=3)

        text(row, name).pack(side="left", padx=12, pady=4)
        text(row, status, color, bold="bold").pack(side="right", padx=12)


# By kareem edit
def add_message(box, words, is_user):
    ctk.CTkLabel(
        box,
        text=words,
        wraplength=450,
        justify="left",
        corner_radius=10,
        fg_color=BLUE if is_user else GRAY,
        text_color="white" if is_user else NAVY,
    ).pack(anchor="e" if is_user else "w", padx=8, pady=5, ipadx=8, ipady=6)


# By kareem edit
def ai_page(parent):

    page = ctk.CTkFrame(parent, fg_color="#f5f8fd")

    text(page, "AI Assistant", size=24, bold="bold").pack(
        anchor="w", padx=25, pady=(10, 0)
    )

    text(page, "Smart insights about your students", "#64708b").pack(
        anchor="w", padx=25
    )

    top = ctk.CTkFrame(page, fg_color="transparent")
    top.pack(fill="x", padx=18, pady=8)

    top.grid_columnconfigure((0, 1), weight=1, uniform="half")

    left = card(top)
    left.grid(row=0, column=0, sticky="nsew", padx=7)

    right = card(top)
    right.grid(row=0, column=1, sticky="nsew", padx=7)

    chart(left)
    predictions(right)

    chat = card(page)
    chat.configure(border_width=2, border_color=PURPLE)

    chat.pack(fill="both", expand=True, padx=25, pady=(5, 15))

    text(chat, "AI Chat Assistant", PURPLE, 16, "bold").pack(
        anchor="w", padx=18, pady=(8, 0)
    )

    bottom = ctk.CTkFrame(chat, fg_color="transparent")
    bottom.pack(side="bottom", fill="x", padx=12, pady=10)

    messages = ctk.CTkScrollableFrame(chat, fg_color="white", height=80)
    messages.pack(fill="both", expand=True, padx=10)

    entry = ctk.CTkEntry(
        bottom, placeholder_text="Ask the AI about your students...", height=38
    )
    entry.pack(side="left", fill="x", expand=True, padx=(0, 8))

    ollama = Ollama()
    history = []

    # By kareem add
    def send():

        words = entry.get().strip()

        if words == "":
            return

        add_message(messages, words, True)
        entry.delete(0, "end")

        history.append({"role": "user", "content": words})

        history_snapshot = history.copy()

        # By kareem add
        def get_response():

            answer = ollama.chat(history_snapshot)

            # By kareem add
            def update_chat():

                history.append({"role": "assistant", "content": answer})

                add_message(messages, answer, False)

            page.after(0, update_chat)

        threading.Thread(target=get_response, daemon=True).start()

    ctk.CTkButton(bottom, text="Send", width=90, height=38, command=send).pack(
        side="right"
    )

    return page
