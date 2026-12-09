from tkinter import ttk
import customtkinter as ctk


def student_table(app):

    # ========== 1. Header: العنوان + الوصف + البحث ==========
    header_frame = ctk.CTkFrame(app, fg_color="transparent")
    header_frame.pack(fill="x", padx=20, pady=(15, 5))

    header_left = ctk.CTkFrame(header_frame, fg_color="transparent")
    header_left.pack(side="left")

    ctk.CTkLabel(
        header_left, text="Students", font=("Arial", 24, "bold"), text_color="#0B1F4B"
    ).pack(anchor="w")

    ctk.CTkLabel(
        header_left,
        text="View and manage all students",
        font=("Arial", 12),
        text_color="#64748B",
    ).pack(anchor="w")

    def search_students(event):

        search_text = search_entry.get().lower().strip()

        for item in table.get_children():
            table.delete(item)

        for i, student in enumerate(students):

            if (
                search_text in student[1].lower()
                or search_text in student[2].lower()
                or search_text in student[3].lower()
            ):
                tag = "even" if i % 2 == 0 else "odd"

                table.insert("", "end", values=student, tags=(tag,))

    search_entry = ctk.CTkEntry(
        header_frame,
        placeholder_text="🔍 Search by name or ID...",
        width=240,
        height=38,
        corner_radius=10,
        border_color="#CBD5E1",
    )
    search_entry.pack(side="right")
    search_entry.bind("<KeyRelease>", search_students)

    # ========== 2. الكارت الأبيض اللي جواه الجدول ==========
    table_frame = ctk.CTkFrame(
        app,
        fg_color="white",
        corner_radius=12,
        border_width=1,
        border_color="#E2E8F0",
    )
    table_frame.pack(fill="both", expand=True, padx=20, pady=10)

    # ========== 3. تنسيق الجدول (ttk.Style) ==========
    style = ttk.Style()
    style.theme_use("clam")  # لازم عشان الألوان تشتغل

    # شكل الصفوف
    style.configure(
        "Treeview",
        background="white",
        fieldbackground="white",
        foreground="#1E293B",
        rowheight=36,
        font=("Arial", 11),
        borderwidth=0,
    )

    # شكل الـ Header
    style.configure(
        "Treeview.Heading",
        background="#0B1F4B",
        foreground="white",
        font=("Arial", 11, "bold"),
        relief="flat",
        padding=(0, 8),
    )
    style.map("Treeview.Heading", background=[("active", "#16306B")])

    # لون الصف المختار
    style.map(
        "Treeview",
        background=[("selected", "#DBEAFE")],
        foreground=[("selected", "#0B1F4B")],
    )

    # ========== 4. إنشاء الجدول ==========
    table = ttk.Treeview(
        table_frame,
        columns=("number", "id", "first_name", "last_name", "gender", "mobile"),
        show="headings",
        height=15,
    )

    # عناوين الأعمدة
    table.heading("number", text="#")
    table.heading("id", text="Student ID")
    table.heading("first_name", text="First Name")
    table.heading("last_name", text="Last Name")
    table.heading("gender", text="Gender")
    table.heading("mobile", text="Mobile")

    # عرض الأعمدة (العمود # ثابت، والباقي بيتمدد)
    table.column("number", width=50, anchor="center", stretch=False)
    table.column("id", width=100, anchor="center")
    table.column("first_name", width=120, anchor="center")
    table.column("last_name", width=120, anchor="center")
    table.column("gender", width=90, anchor="center")
    table.column("mobile", width=140, anchor="center")

    # ========== 5. صفوف متبادلة الألوان (Zebra) ==========
    table.tag_configure("even", background="#F8FAFC")
    table.tag_configure("odd", background="white")

    # ========== 6. البيانات ==========
    students = [
        (1, "ST001", "Ahmed", "Mohamed", "Male", "01234567890"),
        (2, "ST002", "Sara", "Ali", "Female", "01111111111"),
        (3, "ST003", "Mohamed", "Hassan", "Male", "01012345678"),
        (4, "ST004", "Fatma", "Ahmed", "Female", "01098765432"),
        (5, "ST005", "Ali", "Mahmoud", "Male", "01122334455"),
    ]

    for i, student in enumerate(students):
        tag = "even" if i % 2 == 0 else "odd"
        table.insert("", "end", values=student, tags=(tag,))

    # ========== 7. اختيار صف ==========
    def select_student(event):
        selected_item = table.selection()  # بتجيب مجموعة من ال IDs في tuple

        if selected_item:
            student_data = table.item(selected_item[0], "values")
            print(student_data)

    table.bind("<<TreeviewSelect>>", select_student)

    # ========== 8. Vertical Scrollbar ==========
    vertical_scrollbar = ctk.CTkScrollbar(
        table_frame, orientation="vertical", command=table.yview
    )  # command ==> بيربط الشريط بحركة الجدول
    table.configure(
        yscrollcommand=vertical_scrollbar.set
    )  # بيخلي الشريط ينحدث مع حركة الجدول

    # ========== 9. عرض العناصر ==========
    vertical_scrollbar.pack(side="right", fill="y", padx=(0, 6), pady=10)
    table.pack(side="left", fill="both", expand=True, padx=10, pady=10)
