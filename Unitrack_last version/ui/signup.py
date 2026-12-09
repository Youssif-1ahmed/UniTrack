import customtkinter as ctk


# Member 1: design the Sign Up page inside this function
def signup_page(app, go_login):
    frame = ctk.CTkFrame(app, fg_color="#F5F8FE", corner_radius=0)
    frame.pack(fill="both", expand=True)

    ctk.CTkLabel(frame, text="Sign Up", font=("Arial", 30, "bold"), text_color="#0B1F4B").pack(pady=40)
    ctk.CTkButton(frame, text="Back to Login", command=go_login).pack()
