from tkinter import ttk
import customtkinter as ctk


def student_table(app):

    # ==================================================================
    # 1. الهيدر: العنوان والوصف اللي فوق الجدول
    # ==================================================================
    header_frame = ctk.CTkFrame(app, fg_color="transparent")
    header_frame.pack(fill="x", padx=20, pady=(15, 5))

    header_left = ctk.CTkFrame(header_frame, fg_color="transparent")
    header_left.pack(side="left")

    # العنوان
    ctk.CTkLabel(
        header_left, text="Students", font=("Arial", 24, "bold"), text_color="#0B1F4B"
    ).pack(anchor="w")

    # الوصف
    ctk.CTkLabel(
        header_left,
        text="View and manage all students",
        font=("Arial", 12),
        text_color="#64748B",
    ).pack(anchor="w")

    # ==================================================================
    # 2. دالة البحث: بتفلتر الطلاب حسب الكلام المكتوب في خانة البحث
    # ==================================================================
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

    # ==================================================================
    # 3. خانة البحث: الـ Entry اللي على يمين الهيدر وربطها بدالة البحث
    # ==================================================================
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

    # ==================================================================
    # 4. شريط الأكشن: الـ Frame اللي بين الهيدر والجدول + نص الطالب المختار
    # ==================================================================
    action_bar = ctk.CTkFrame(app, fg_color="transparent")
    action_bar.pack(fill="x", padx=20, pady=(5, 5))

    # النص اللي على الشمال وبيعرض الطالب المختار
    selected_label = ctk.CTkLabel(
        action_bar,
        text="No student selected",
        font=("Arial", 12),
        text_color="#64748B",
    )
    selected_label.pack(side="left")

    # ==================================================================
    # 5. الأزرار: Edit و Delete و Refresh على يمين الشريط
    # ==================================================================
    buttons_frame = ctk.CTkFrame(action_bar, fg_color="transparent")
    buttons_frame.pack(side="right")

    # زرار التعديل
    edit_button = ctk.CTkButton(
        buttons_frame,
        text="Edit",
        width=85,
        height=34,
        corner_radius=8,
        fg_color="#0B1F4B",
        hover_color="#16306B",
    )
    edit_button.pack(side="left", padx=5)

    # زرار الحذف
    delete_button = ctk.CTkButton(
        buttons_frame,
        text="Delete",
        width=85,
        height=34,
        corner_radius=8,
        fg_color="#DC2626",
        hover_color="#B91C1C",
    )
    delete_button.pack(side="left", padx=5)

    # زرار إعادة التحميل
    refresh_button = ctk.CTkButton(
        buttons_frame,
        text="Refresh",
        width=85,
        height=34,
        corner_radius=8,
        fg_color="white",
        hover_color="#F1F5F9",
        border_width=1,
        border_color="#CBD5E1",
        text_color="#0B1F4B",
    )
    refresh_button.pack(side="left", padx=5)

    # ==================================================================
    # 6. الكارت الأبيض اللي جواه الجدول
    # ==================================================================
    table_frame = ctk.CTkFrame(
        app,
        fg_color="white",
        corner_radius=12,
        border_width=1,
        border_color="#E2E8F0",
    )
    table_frame.pack(fill="both", expand=True, padx=20, pady=10)

    # ==================================================================
    # 7. تنسيق شكل الجدول (ttk.Style): الصفوف والهيدر والصف المختار
    # ==================================================================
    style = ttk.Style()
    style.theme_use("clam")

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

    # ==================================================================
    # 8. إنشاء الجدول: الأعمدة وعناوينها وعرض كل عمود
    # ==================================================================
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

    # عرض الأعمدة
    table.column("number", width=50, anchor="center", stretch=False)
    table.column("id", width=100, anchor="center")
    table.column("first_name", width=120, anchor="center")
    table.column("last_name", width=120, anchor="center")
    table.column("gender", width=90, anchor="center")
    table.column("mobile", width=140, anchor="center")

    # ==================================================================
    # 9. ألوان الصفوف المتبادلة (Zebra)
    # ==================================================================
    table.tag_configure("even", background="#F8FAFC")
    table.tag_configure("odd", background="white")

    # ==================================================================
    # 10. بيانات الطلاب وإضافتها للجدول
    # ==================================================================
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

    # ==================================================================
    # 11. اختيار صف: بيجيب بيانات الطالب ويحدث النص اللي في شريط الأكشن
    # ==================================================================
    def select_student(event):
        selected_item = table.selection()

        if selected_item:
            student_data = table.item(selected_item[0], "values")

            selected_label.configure(
                text=f"Selected: {student_data[1]} — {student_data[2]} {student_data[3]}"
            )

    table.bind("<<TreeviewSelect>>", select_student)

    # ==================================================================
    # 12. الـ Scrollbar الرأسي وربطه بالجدول
    # ==================================================================
    vertical_scrollbar = ctk.CTkScrollbar(
        table_frame, orientation="vertical", command=table.yview
    )

    table.configure(yscrollcommand=vertical_scrollbar.set)

    # ==================================================================
    # 13. عرض الجدول والـ Scrollbar على الشاشة
    # ==================================================================
    vertical_scrollbar.pack(side="right", fill="y", padx=(0, 6), pady=10)
    table.pack(side="left", fill="both", expand=True, padx=10, pady=10)
