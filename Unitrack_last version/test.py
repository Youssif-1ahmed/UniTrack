from tkinter import ttk
import customtkinter as ctk


def student_table(app):

    # عنوان الصفحة والوصف
    header_frame = ctk.CTkFrame(app, fg_color="transparent")
    header_frame.pack(fill="x", padx=20, pady=(15, 5))

    # الجزء الشمال
    header_left = ctk.CTkFrame(header_frame, fg_color="transparent")
    header_left.pack(side="left")

    # عنوان الصفحة
    ctk.CTkLabel(
        header_left, text="Students", font=("Arial", 24, "bold"), text_color="#0B1F4B"
    ).pack(anchor="w")

    # وصف الصفحة
    ctk.CTkLabel(
        header_left,
        text="View and manage all students",
        font=("Arial", 12),
        text_color="#64748B",
    ).pack(anchor="w")

    # مربع البحث
    search_entry = ctk.CTkEntry(
        header_frame,
        placeholder_text="🔍 Search by name or ID...",
        width=220,
        height=35,
    )
    search_entry.pack(side="right")

    table_frame = ctk.CTkFrame(app, fg_color="transparent")
    table_frame.pack(fill="both", expand=True, padx=10, pady=10)

    # 1. إنشاء الجدول
    table = ttk.Treeview(
        table_frame,
        columns=("number", "id", "first_name", "last_name", "gender", "mobile"),
        show="headings",
        height=15,
    )

    # 2. عناوين الأعمدة
    table.heading("number", text="#")
    table.heading("id", text="Student ID")
    table.heading("first_name", text="First Name")
    table.heading("last_name", text="Last Name")
    table.heading("gender", text="Gender")
    table.heading("mobile", text="Mobile")

    # 3. تحديد عرض الأعمدة
    table.column("number", width=35, anchor="center")
    table.column("id", width=85, anchor="center")
    table.column("first_name", width=95, anchor="center")
    table.column("last_name", width=95, anchor="center")
    table.column("gender", width=75, anchor="center")
    table.column("mobile", width=110, anchor="center")

    # 4. بيانات الطلاب التجريبية
    students = [
        (1, "ST001", "Ahmed", "Mohamed", "Male", "01234567890"),
        (2, "ST002", "Sara", "Ali", "Female", "01111111111"),
        (3, "ST003", "Mohamed", "Hassan", "Male", "01012345678"),
        (4, "ST004", "Fatma", "Ahmed", "Female", "01098765432"),
        (5, "ST005", "Ali", "Mahmoud", "Male", "01122334455"),
    ]

    # 5. إضافة البيانات للجدول
    for student in students:
        table.insert("", "end", values=student)

        # اختيار صف من الجدول

    def select_student(event):
        selected_item = table.selection()
        print(selected_item)

    # ربط اختيار الصف بالدالة
    table.bind("<<TreeviewSelect>>", select_student)

    # 6. إنشاء Vertical Scrollbar
    vertical_scrollbar = ctk.CTkScrollbar(table_frame, orientation="vertical")

    # 7. ربط Vertical Scrollbar
    table.configure(
        yscrollcommand=vertical_scrollbar.set
    )  # الجدول بيحدّث مكان مؤشر الـ Scrollbar.
    vertical_scrollbar.configure(
        command=table.yview
    )  # الـ Scrollbar بيحرك الجدول لما المستخدم يسحبه.

    # 8. إنشاء Horizontal Scrollbar
    horizontal_scrollbar = ctk.CTkScrollbar(table_frame, orientation="horizontal")

    # 9. ربط Horizontal Scrollbar
    table.configure(xscrollcommand=horizontal_scrollbar.set)
    horizontal_scrollbar.configure(command=table.xview)

    # 12. عرض Horizontal Scrollbar
    horizontal_scrollbar.pack(side="bottom", fill="x", padx=10, pady=5)

    # 11. عرض Vertical Scrollbar
    vertical_scrollbar.pack(side="right", fill="y", pady=10)

    # 12. عرض الجدول
    table.pack(side="left", fill="both", expand=True, padx=10, pady=10)
