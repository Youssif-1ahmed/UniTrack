import customtkinter as ctk


# Member 2: add the rest of the fields and buttons, and return them in the dictionary
def student_form(parent):
    ctk.CTkLabel(parent, text="Register Student", font=("Arial", 24, "bold"), text_color="#0B1F4B").pack(pady=20)

    first_name = ctk.CTkEntry(parent, placeholder_text="First Name", width=250)
    first_name.pack(pady=8)

    add_button = ctk.CTkButton(parent, text="Add", width=250)
    add_button.pack(pady=8)

    return {"first_name": first_name, "add_button": add_button}
