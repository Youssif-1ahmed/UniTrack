import os
from tkinter import messagebox

import customtkinter as ctk
from PIL import Image

from Backend.login import login_user, set_current_user

# path of the assets folder, works from any location
ASSETS = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets"
)


def login_page(app, go_dashboard, go_signup):
    login_frame = ctk.CTkFrame(app, fg_color="#F5F8FE", corner_radius=0)
    login_frame.pack(fill="both", expand=True)

    # Top-left wave
    wave_top_image = ctk.CTkImage(
        light_image=Image.open(os.path.join(ASSETS, "images", "wave_top.png")),
        size=(300, 200),
    )
    wave_top = ctk.CTkLabel(login_frame, image=wave_top_image, text="")
    wave_top.place(x=0, y=0)

    # Bottom-right wave
    wave_bottom_image = ctk.CTkImage(
        light_image=Image.open(os.path.join(ASSETS, "images", "wave_bottom.png")),
        size=(320, 142),
    )
    wave_bottom = ctk.CTkLabel(login_frame, image=wave_bottom_image, text="")
    wave_bottom.place(relx=1.0, rely=1.0, anchor="se")

    logo_image = ctk.CTkImage(
        light_image=Image.open(os.path.join(ASSETS, "images", "graduate.png")),
        dark_image=Image.open(os.path.join(ASSETS, "images", "graduate.png")),
        size=(110, 110),
    )

    logo_label = ctk.CTkLabel(login_frame, image=logo_image, text="")
    logo_label.pack(pady=(15, 5))

    title_label = ctk.CTkLabel(
        login_frame, text="UniTrack", font=("Arial", 30, "bold"), text_color="#0B1F4B"
    )
    title_label.pack(pady=(5, 5))

    subtitle_label = ctk.CTkLabel(
        login_frame,
        text="Login to your account",
        font=("Arial", 15),
        text_color="#5B6B82",
    )
    subtitle_label.pack(pady=(0, 25))

    username_frame = ctk.CTkFrame(
        login_frame,
        fg_color="#FFFFFF",
        width=320,
        height=45,
        corner_radius=10,
        border_width=1,
        border_color="#C9D6E8",
    )
    username_frame.pack(pady=6)
    username_frame.pack_propagate(False)

    user_icon = ctk.CTkImage(
        light_image=Image.open(os.path.join(ASSETS, "icon", "user.png")),
        dark_image=Image.open(os.path.join(ASSETS, "icon", "user.png")),
        size=(22, 22),
    )

    user_icon_label = ctk.CTkLabel(username_frame, image=user_icon, text="")
    user_icon_label.pack(side="left", padx=(10, 5))

    username_entry = ctk.CTkEntry(
        username_frame,
        placeholder_text="Username",
        width=250,
        height=40,
        font=("Arial", 14),
        fg_color="#FFFFFF",
        text_color="#26354A",
        placeholder_text_color="#8A97AA",
        border_color="#C9D6E8",
        border_width=0,
        corner_radius=0,
    )
    username_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))

    lock_icon = ctk.CTkImage(
        light_image=Image.open(os.path.join(ASSETS, "icon", "password.png")),
        dark_image=Image.open(os.path.join(ASSETS, "icon", "password.png")),
        size=(20, 20),
    )

    password_frame = ctk.CTkFrame(
        login_frame,
        fg_color="#FFFFFF",
        width=320,
        height=45,
        corner_radius=10,
        border_width=1,
        border_color="#C9D6E8",
    )
    password_frame.pack(pady=6)
    password_frame.pack_propagate(False)

    lock_label = ctk.CTkLabel(password_frame, image=lock_icon, text="")
    lock_label.pack(side="left", padx=(10, 5))

    password_entry = ctk.CTkEntry(
        password_frame,
        placeholder_text="Password",
        width=210,
        height=40,
        font=("Arial", 14),
        fg_color="transparent",
        text_color="#26354A",
        placeholder_text_color="#8A97AA",
        border_width=0,
        corner_radius=0,
        show="*",
    )
    password_entry.pack(side="left", fill="x", expand=True)

    eye_icon = ctk.CTkImage(
        light_image=Image.open(os.path.join(ASSETS, "icon", "eye.png")),
        dark_image=Image.open(os.path.join(ASSETS, "icon", "eye.png")),
        size=(22, 22),
    )
    eyeoff_icon = ctk.CTkImage(
        light_image=Image.open(os.path.join(ASSETS, "icon", "eye_off.png")),
        dark_image=Image.open(os.path.join(ASSETS, "icon", "eye_off.png")),
        size=(22, 22),
    )

    def toggle_password():
        if password_entry.cget("show") == "*":
            password_entry.configure(show="")
            show_button.configure(image=eyeoff_icon)
        else:
            password_entry.configure(show="*")
            show_button.configure(image=eye_icon)

    show_button = ctk.CTkButton(
        password_frame,
        text="",
        image=eye_icon,
        width=35,
        height=35,
        fg_color="transparent",
        text_color="#1E3A5F",
        hover_color="#EAF1FA",
        command=toggle_password,
    )

    show_button.pack(side="right", padx=5)

    def login():
        username = username_entry.get().strip()
        password = password_entry.get()
        if username == "" or password == "":
            messagebox.showerror("Error", "Enter username and password")
            return
        user = login_user(username, password)
        if user is None:
            messagebox.showerror("Error", "Invalid username or password")
            return
        set_current_user(user)
        go_dashboard()

    login_button = ctk.CTkButton(
        login_frame,
        text="Login",
        width=320,
        height=45,
        font=("Arial", 16, "bold"),
        fg_color="#0F5FD7",
        text_color="#FFFFFF",
        hover_color="#0B4DB3",
        corner_radius=10,
        border_width=0,
        command=login,
    )
    login_button.pack(pady=(20, 15))

    or_frame = ctk.CTkFrame(login_frame, fg_color="transparent", width=320)

    or_frame.pack(pady=10)

    left_line = ctk.CTkFrame(or_frame, width=135, height=2, fg_color="#C9D6E8")
    left_line.pack(side="left", padx=5)

    or_label = ctk.CTkLabel(
        or_frame, text="or", font=("Arial", 13), text_color="#5B6B82"
    )
    or_label.pack(side="left", padx=8)

    right_line = ctk.CTkFrame(or_frame, width=135, height=2, fg_color="#C9D6E8")
    right_line.pack(side="left", padx=5)

    signup_button = ctk.CTkButton(
        login_frame,
        text="Create New Account",
        width=320,
        height=45,
        font=("Arial", 14, "bold"),
        fg_color="#FFFFFF",
        text_color="#1E3A5F",
        hover_color="#EAF1FA",
        border_color="#1E3A5F",
        border_width=1,
        corner_radius=10,
        command=go_signup,
    )
    signup_button.pack(pady=10)
