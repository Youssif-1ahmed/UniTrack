import os
from tkinter import messagebox
import customtkinter as ctk
from PIL import Image

FOLDER = os.path.dirname(os.path.abspath(__file__))
NAVY = "#032157"
BLUE = "#0670f8"
students = []   # هنا بنحفظ الطلاب


def icon(name, w=24, h=24):
    path = os.path.join(FOLDER, "..", "assets", "register_icons", name + ".png")
    return ctk.CTkImage(Image.open(path), size=(w, h))

def label(form, text, row, column):
    ctk.CTkLabel(form, text=text, text_color=NAVY, font=("Arial", 15, "bold")).grid(
        row=row, column=column, sticky="w", padx=15, pady=(20, 5))

def box(form, image, row, column):
    frame = ctk.CTkFrame(form, fg_color="white", border_width=1, border_color="#cdd9f5")
    frame.grid(row=row, column=column, padx=15, sticky="new")
    ctk.CTkLabel(frame, text="", image=icon(image, 20, 20)).pack(side="left", padx=8, pady=6)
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
        students.append([first, last, gender, mobile])
        messagebox.showinfo("Done", "Student saved")
        reset(first_entry, last_entry, gender_menu, mobile_entry)

def reset(first_entry, last_entry, gender_menu, mobile_entry):
    first_entry.delete(0, "end")
    last_entry.delete(0, "end")
    mobile_entry.delete(0, "end")
    gender_menu.set("Select gender")
    first_entry.winfo_toplevel().focus()   

# main الفانكشن اللي هتناديها من 
def student_form(parent):

    main = ctk.CTkFrame(parent, fg_color="transparent")
    main.pack(side="left", fill="both", expand=True, padx=28, pady=20)

    ctk.CTkLabel(main, text="  Register New Student", image=icon("title", 52, 52),
                 compound="left", text_color=NAVY, font=("Arial", 30, "bold")).pack(anchor="w")
    ctk.CTkLabel(main, text="Add a new student to the system",
                 text_color="#475577", font=("Arial", 16)).pack(anchor="w", padx=70)
    ctk.CTkFrame(main, height=2, fg_color="#cdd9f5").pack(fill="x", pady=15)

    panel = ctk.CTkFrame(main, width=310, fg_color="#e5eefd", corner_radius=15)
    panel.pack(side="left", fill="y")
    ctk.CTkLabel(panel, text="", image=icon("student", 280, 402)).pack(expand=True, padx=15)

    # ---------- الفورم ----------
    form = ctk.CTkFrame(main, fg_color="white", corner_radius=15)
    form.pack(side="left", fill="both", expand=True, padx=(20, 0))
    form.grid_columnconfigure((0, 1), weight=1)
    form.grid_rowconfigure((1, 3, 4), weight=1)   

    label(form, "First Name:", 0, 0)
    first_entry = ctk.CTkEntry(form, placeholder_text="Enter first name", height=42)
    first_entry.grid(row=1, column=0, padx=15, sticky="new")

    label(form, "Last Name:", 0, 1)
    last_entry = ctk.CTkEntry(form, placeholder_text="Enter last name", height=42)
    last_entry.grid(row=1, column=1, padx=15, sticky="new")

    label(form, "Gender:", 2, 0)
    gender_menu = ctk.CTkOptionMenu(box(form, "person", 3, 0), values=["Male", "Female"],
                                    fg_color="white", button_color="white",
                                    button_hover_color="#e6edfb", text_color=NAVY)
    gender_menu.set("Select gender")
    gender_menu.pack(side="left", fill="x", expand=True, padx=(0, 5))

    label(form, "Mobile:", 2, 1)
    mobile_entry = ctk.CTkEntry(box(form, "phone", 3, 1), placeholder_text="Enter mobile number",
                                border_width=0, fg_color="white")
    mobile_entry.pack(side="left", fill="x", expand=True, padx=(0, 5))

    fields = (first_entry, last_entry, gender_menu, mobile_entry)

    ctk.CTkButton(form, text="Save", image=icon("save"), fg_color=BLUE, height=55,
                  font=("Arial", 18, "bold"), command=lambda: save(*fields)).grid(
        row=4, column=0, padx=15, pady=20, sticky="ew")
    ctk.CTkButton(form, text="Reset", image=icon("reset"), fg_color="#64708b",
                  hover_color="#505b74", height=55, font=("Arial", 18, "bold"),
                  command=lambda: reset(*fields)).grid(row=4, column=1, padx=15, pady=20, sticky="ew")
    