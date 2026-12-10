import os

import customtkinter as ctk
from PIL import Image
from tkinter import messagebox
from Backend.signup import register_user

# path of the assets folder, works from any location
ASSETS = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets"
)


# Member 1: design the Sign Up page inside this function
def signup_page(app, go_login):
    frame = ctk.CTkFrame(app, fg_color="#F5F8FE", corner_radius=0)
    frame.pack(fill="both", expand=True)

    # Images
    logo_image = ctk.CTkImage(
        light_image=Image.open(os.path.join(ASSETS, "images", "graduate.png")),
        size=(90, 90),
    )
    user_icon = ctk.CTkImage(
        light_image=Image.open(os.path.join(ASSETS, "icon", "user.png")), size=(20, 20)
    )
    lock_icon = ctk.CTkImage(
        light_image=Image.open(os.path.join(ASSETS, "icon", "password.png")),
        size=(20, 20),
    )

    # Waves (sides)
    wave_top_image = ctk.CTkImage(
        light_image=Image.open(os.path.join(ASSETS, "images", "wave_top.png")),
        size=(300, 200),
    )
    wave_bottom_image = ctk.CTkImage(
        light_image=Image.open(os.path.join(ASSETS, "images", "wave_bottom.png")),
        size=(320, 142),
    )
    ctk.CTkLabel(frame, text="", image=wave_top_image).place(x=0, y=0)
    ctk.CTkLabel(frame, text="", image=wave_bottom_image).place(
        relx=1.0, rely=1.0, anchor="se"
    )

    # White Card
    card = ctk.CTkFrame(
        frame,
        fg_color="#F6F9FF",
        corner_radius=20,
        border_width=1,
        border_color="#D6E0F5",
        width=340,
        height=560,
    )
    card.pack(anchor="center", pady=20)
    card.pack_propagate(False)

    # Graduation Cap
    ctk.CTkLabel(card, text="", image=logo_image).pack(pady=(35, 5))

    # Sign Up Title
    ctk.CTkLabel(
        card, text="Sign Up", font=("Arial", 32, "bold"), text_color="#0B1F4B"
    ).pack(pady=(5, 20))

    # Username
    username_box = ctk.CTkFrame(
        card,
        width=280,
        height=44,
        corner_radius=8,
        fg_color="#FFFFFF",
        border_color="#D0D7E5",
        border_width=1,
    )
    username_box.pack(pady=8)
    username_box.pack_propagate(False)

    ctk.CTkLabel(username_box, text="", image=user_icon).pack(side="left", padx=(10, 5))

    username_entry = ctk.CTkEntry(
        username_box,
        placeholder_text="Username",
        placeholder_text_color="#8A94A6",
        fg_color="transparent",
        border_width=0,
        text_color="#0B1F4B",
        font=("Arial", 14),
    )
    username_entry.pack(side="left", fill="both", expand=True)

    # Password
    password_box = ctk.CTkFrame(
        card,
        width=280,
        height=44,
        corner_radius=8,
        fg_color="#FFFFFF",
        border_color="#D0D7E5",
        border_width=1,
    )
    password_box.pack(pady=8)
    password_box.pack_propagate(False)

    ctk.CTkLabel(password_box, text="", image=lock_icon).pack(side="left", padx=(10, 5))

    password_entry = ctk.CTkEntry(
        password_box,
        placeholder_text="Password",
        placeholder_text_color="#8A94A6",
        fg_color="transparent",
        border_width=0,
        text_color="#0B1F4B",
        font=("Arial", 14),
        show="*",
    )
    password_entry.pack(side="left", fill="both", expand=True)

    # Confirm Password
    confirm_box = ctk.CTkFrame(
        card,
        width=280,
        height=44,
        corner_radius=8,
        fg_color="#FFFFFF",
        border_color="#D0D7E5",
        border_width=1,
    )
    confirm_box.pack(pady=8)
    confirm_box.pack_propagate(False)

    ctk.CTkLabel(confirm_box, text="", image=lock_icon).pack(side="left", padx=(10, 5))

    confirm_password_entry = ctk.CTkEntry(
        confirm_box,
        placeholder_text="Confirm Password",
        placeholder_text_color="#8A94A6",
        fg_color="transparent",
        border_width=0,
        text_color="#0B1F4B",
        font=("Arial", 14),
        show="*",
    )
    confirm_password_entry.pack(side="left", fill="both", expand=True)

    def signup():
        username = username_entry.get().strip()
        password = password_entry.get()
        confirm = confirm_password_entry.get()

        success, message = register_user(username, password, confirm)

        if success:
            messagebox.showinfo("Success", message)
            go_login()
        else:
            messagebox.showerror("Error", message)

    # Create Account
    ctk.CTkButton(
        card,
        text="Create Account",
        width=280,
        height=46,
        corner_radius=8,
        font=("Arial", 16, "bold"),
        fg_color="#1456D9",
        hover_color="#0F43AD",
        text_color="#FFFFFF",
        command=signup,
    ).pack(pady=(20, 15))

    # Login Section
    ctk.CTkLabel(
        card, text="Already have an account?", font=("Arial", 13), text_color="#1A1A2E"
    ).pack(pady=(10, 0))

    ctk.CTkButton(
        card,
        text="Login",
        width=60,
        font=("Arial", 13, "bold"),
        fg_color="transparent",
        text_color="#1456D9",
        hover_color="#E3ECFC",
        command=go_login,
    ).pack()
