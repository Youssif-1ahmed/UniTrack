import os
from tkinter import messagebox
import customtkinter as ctk
from PIL import Image
from Backend.students import add_student

FOLDER = os.path.dirname(os.path.abspath(__file__))
NAVY = "#032157"
BLUE = "#0670f8"
LINE = "#cdd9f5"
students = []


# assets/register_icons
def icon(name, w=24, h=24):
    path = os.path.join(FOLDER, "..", "assets", "register_icons", name + ".png")
    return ctk.CTkImage(Image.open(path), size=(w, h))


def label(form, text, row):
    ctk.CTkLabel(form, text=text, text_color=NAVY, font=("Arial", 15, "bold")).grid(
        row=row, column=0, columnspan=2, sticky="w", padx=25, pady=(10, 4)
    )


def entry(form, placeholder, row):
    box = ctk.CTkEntry(
        form,
        placeholder_text=placeholder,
        height=42,
        fg_color="white",
        border_color=LINE,
        border_width=1,
        text_color=NAVY,
        placeholder_text_color="#8a94ad",
    )
    box.grid(row=row, column=0, columnspan=2, padx=25, sticky="new")
    return box


def box(form, image, row):
    frame = ctk.CTkFrame(form, fg_color="white", border_width=1, border_color=LINE)
    frame.grid(row=row, column=0, columnspan=2, padx=25, sticky="new")
    ctk.CTkLabel(frame, text="", image=icon(image, 20, 20)).pack(
        side="left", padx=8, pady=6
    )
    return frame


def save(first_entry, last_entry, gender_menu, mobile_entry):
    first = first_entry.get().strip()
    last = last_entry.get().strip()
    gender = gender_menu.get()
    mobile = mobile_entry.get().strip()

    if first == "" or last == "" or mobile == "" or gender == "Select gender":
        messagebox.showerror("Error", "Please fill all fields")
    elif not mobile.isdigit():
        messagebox.showerror("Error", "Mobile must be numbers only")
    else:
        success, message = add_student(first, last, gender, mobile)
        if success:
            messagebox.showinfo("Done", message)
            reset(first_entry, last_entry, gender_menu, mobile_entry)
        else:
            messagebox.showerror("Error", message)


def reset(first_entry, last_entry, gender_menu, mobile_entry):
    first_entry.delete(0, "end")
    last_entry.delete(0, "end")
    mobile_entry.delete(0, "end")
    gender_menu.set("Select")
    first_entry.winfo_toplevel().focus()


def student_form(parent):
    main = ctk.CTkFrame(parent, fg_color="transparent")
    main.pack(side="left", fill="both", expand=True, padx=28, pady=15)

    ctk.CTkLabel(
        main,
        text="  Register New Student",
        image=icon("title", 52, 52),
        compound="left",
        text_color=NAVY,
        font=("Arial", 30, "bold"),
    ).pack(anchor="w")
    ctk.CTkLabel(
        main,
        text="Add a new student to the system",
        text_color=NAVY,
        font=("Arial", 16),
    ).pack(anchor="w", padx=70, pady=(0, 10))

    # ---------- الصورة ----------
    panel = ctk.CTkFrame(main, width=310, fg_color="#e5eefd", corner_radius=15)
    panel.pack(side="left", fill="y")
    ctk.CTkLabel(panel, text="", image=icon("student", 280, 402)).pack(
        expand=True, padx=15
    )

    form = ctk.CTkFrame(main, fg_color="white", corner_radius=15)
    form.pack(side="left", fill="both", expand=True, padx=(20, 0))
    form.grid_columnconfigure((0, 1), weight=1)
    form.grid_rowconfigure((1, 3, 5, 7, 8), weight=1)

    label(form, "First Name:", 0)
    first_entry = entry(form, "Enter first name", 1)

    label(form, "Last Name:", 2)
    last_entry = entry(form, "Enter last name", 3)

    label(form, "Gender:", 4)
    gender_menu = ctk.CTkOptionMenu(
        box(form, "person", 5),
        values=["Male", "Female"],
        fg_color="white",
        button_color="white",
        button_hover_color="#e6edfb",
        text_color=NAVY,
    )
    gender_menu.set("Select")
    gender_menu.pack(side="left", fill="x", expand=True, padx=(0, 5))

    label(form, "Mobile:", 6)
    mobile_entry = ctk.CTkEntry(
        box(form, "phone", 7),
        placeholder_text="Enter mobile number",
        border_width=0,
        fg_color="white",
        text_color=NAVY,
    )
    mobile_entry.pack(side="left", fill="x", expand=True, padx=(0, 5))

    fields = (first_entry, last_entry, gender_menu, mobile_entry)

    ctk.CTkButton(
        form,
        text="Save",
        image=icon("save"),
        fg_color=BLUE,
        height=55,
        font=("Arial", 18, "bold"),
        command=lambda: save(*fields),
    ).grid(row=8, column=0, padx=(25, 8), pady=15, sticky="ew")
    ctk.CTkButton(
        form,
        text="Reset",
        image=icon("reset"),
        fg_color="#64708b",
        hover_color="#505b74",
        height=55,
        font=("Arial", 18, "bold"),
        command=lambda: reset(*fields),
    ).grid(row=8, column=1, padx=(8, 25), pady=15, sticky="ew")
