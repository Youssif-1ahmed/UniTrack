import customtkinter as ctk


# Member 2: the summary page (numbers will come from the database later)
def home_page(parent):
    ctk.CTkLabel(parent, text="Dashboard", font=("Arial", 24, "bold"), text_color="#0B1F4B").pack(pady=20)
    ctk.CTkLabel(parent, text="Total Students: 0", text_color="#26354A").pack(pady=5)
    ctk.CTkLabel(parent, text="Male: 0", text_color="#26354A").pack(pady=5)
    ctk.CTkLabel(parent, text="Female: 0", text_color="#26354A").pack(pady=5)
