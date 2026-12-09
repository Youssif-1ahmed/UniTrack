import customtkinter as ctk


# Member 2: design the sidebar here. Keep the return line at the end.
def dashboard_page(app, go_login, go_home, go_register, go_students):
    frame = ctk.CTkFrame(app, fg_color="#F5F8FE", corner_radius=0)
    frame.pack(fill="both", expand=True)

    sidebar = ctk.CTkFrame(frame, width=180, fg_color="#0B1F4B", corner_radius=0)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    ctk.CTkLabel(
        sidebar, text="UniTrack", font=("Arial", 22, "bold"), text_color="#FFFFFF"
    ).pack(pady=20)
    ctk.CTkButton(sidebar, text="Dashboard", command=go_home).pack(pady=6)
    ctk.CTkButton(sidebar, text="Register", command=go_register).pack(pady=6)
    ctk.CTkButton(sidebar, text="Students", command=go_students).pack(pady=6)
    ctk.CTkButton(sidebar, text="Logout", command=go_login).pack(side="bottom", pady=20)

    content = ctk.CTkFrame(frame, fg_color="#FFFFFF")
    content.pack(side="left", fill="both", expand=True, padx=15, pady=15)

    return content
