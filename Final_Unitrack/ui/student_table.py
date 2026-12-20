from tkinter import ttk, messagebox
import customtkinter as ctk
from Backend.students import (
    get_all_students,
    search_students as search_students_backend,
    delete_student,
    update_student,
)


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
        search_text = search_entry.get().strip()
        filtered_students = search_students_backend(search_text)
        load_students(filtered_students)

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
    # 10. تحميل بيانات الطلاب: بتمسح الجدول وتملاه من جديد (وبتتربط بزرار Refresh)
    # ==================================================================
    def load_students(student_data=None):
        if student_data is None:
            student_data = get_all_students()
        for item in table.get_children():
            table.delete(item)
        for i, student in enumerate(student_data):
            values = (
                i + 1,
                student["student_id"],
                student["first_name"],
                student["last_name"],
                student["gender"],
                student["mobile"],
            )
            tag = "even" if i % 2 == 0 else "odd"
            table.insert("", "end", values=values, tags=(tag,))

    load_students()
    refresh_button.configure(command=load_students)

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
    # 12. حذف طالب: بيتأكد إن في صف مختار، بيطلب تأكيد، وبعدها يحذف ويحدث الجدول
    # ==================================================================
    def delete_selected_student():

        selected_item = table.selection()

        if not selected_item:
            messagebox.showwarning("Warning", "Please select a student first")
            return

        # جلب بيانات الطالب المختار
        student_data = table.item(selected_item[0], "values")
        student_id = student_data[1]

        # رسالة تأكيد قبل الحذف
        confirm = messagebox.askyesno(
            "Confirm Delete", f"Are you sure you want to delete student {student_id}?"
        )
        if not confirm:
            return

        # تنفيذ الحذف من الـ Backend
        success, message = delete_student(student_id)

        if success:
            messagebox.showinfo("Success", message)
            load_students()
            selected_label.configure(text="No student selected")
        else:
            messagebox.showerror("Error", message)

    delete_button.configure(command=delete_selected_student)

    # ==================================================================
    # 13. تعديل طالب: بتفتح نافذة التعديل ببيانات الطالب المختار
    # ==================================================================
    def edit_selected_student():

        selected_item = table.selection()

        if not selected_item:
            messagebox.showwarning("Warning", "Please select a student first")
            return

        # ----------------------------------------------------------
        # 13.1 جلب بيانات الطالب المختار من الجدول
        # ----------------------------------------------------------
        student_data = table.item(selected_item[0], "values")
        student_id = student_data[1]
        first_name = student_data[2]
        last_name = student_data[3]
        gender = student_data[4]
        mobile = student_data[5]

        # ----------------------------------------------------------
        # 13.2 إنشاء النافذة وضبط حجمها وتوسيطها فوق النافذة الرئيسية
        # ----------------------------------------------------------
        edit_window = ctk.CTkToplevel(app)

        edit_window.title("Edit Student")
        edit_window.configure(fg_color="#F1F5F9")
        edit_window.resizable(False, False)

        window_width = 420
        window_height = 560
        app.update_idletasks()
        pos_x = app.winfo_x() + (app.winfo_width() - window_width) // 2
        pos_y = app.winfo_y() + (app.winfo_height() - window_height) // 2
        edit_window.geometry(f"{window_width}x{window_height}+{pos_x}+{max(pos_y, 0)}")

        edit_window.transient(app)
        edit_window.grab_set()

        # ----------------------------------------------------------
        # 13.3 هيدر النافذة: شريط كحلي فيه العنوان ورقم الطالب
        # ----------------------------------------------------------
        edit_header = ctk.CTkFrame(
            edit_window, fg_color="#0B1F4B", corner_radius=0, height=90
        )
        edit_header.pack(fill="x")
        edit_header.pack_propagate(False)

        ctk.CTkLabel(
            edit_header,
            text="Edit Student Information",
            font=("Arial", 20, "bold"),
            text_color="white",
        ).pack(pady=(18, 2))

        ctk.CTkLabel(
            edit_header,
            text=f"Student ID: {student_id}",
            font=("Arial", 12),
            text_color="#BFDBFE",
        ).pack()

        # ----------------------------------------------------------
        # 13.4 كارت الحقول: الكارت الأبيض اللي جواه خانات التعديل
        # ----------------------------------------------------------
        form_card = ctk.CTkFrame(
            edit_window,
            fg_color="white",
            corner_radius=12,
            border_width=1,
            border_color="#E2E8F0",
        )
        form_card.pack(fill="both", expand=True, padx=20, pady=(20, 10))

        # First Name
        ctk.CTkLabel(
            form_card,
            text="First Name",
            font=("Arial", 12, "bold"),
            text_color="#0B1F4B",
        ).pack(anchor="w", padx=25, pady=(20, 3))
        first_entry = ctk.CTkEntry(
            form_card,
            placeholder_text="First Name",
            width=320,
            height=38,
            corner_radius=8,
            border_width=2,
            border_color="#CBD5E1",
            fg_color="white",
            text_color="#1E293B",
        )
        first_entry.pack(padx=25)
        first_entry.insert(0, first_name)

        # Last Name
        ctk.CTkLabel(
            form_card,
            text="Last Name",
            font=("Arial", 12, "bold"),
            text_color="#0B1F4B",
        ).pack(anchor="w", padx=25, pady=(14, 3))
        last_entry = ctk.CTkEntry(
            form_card,
            placeholder_text="Last Name",
            width=320,
            height=38,
            corner_radius=8,
            border_width=2,
            border_color="#CBD5E1",
            fg_color="white",
            text_color="#1E293B",
        )
        last_entry.pack(padx=25)
        last_entry.insert(0, last_name)

        # Gender
        ctk.CTkLabel(
            form_card,
            text="Gender",
            font=("Arial", 12, "bold"),
            text_color="#0B1F4B",
        ).pack(anchor="w", padx=25, pady=(14, 3))
        gender_menu = ctk.CTkComboBox(
            form_card,
            values=["Male", "Female"],
            width=320,
            height=38,
            corner_radius=8,
            border_width=2,
            border_color="#CBD5E1",
            fg_color="white",
            button_color="#E2E8F0",
            button_hover_color="#CBD5E1",
            text_color="#1E293B",
            dropdown_fg_color="white",
            dropdown_text_color="#1E293B",
            dropdown_hover_color="#DBEAFE",
            state="readonly",
        )
        gender_menu.pack(padx=25)
        gender_menu.set(gender)

        # Mobile
        ctk.CTkLabel(
            form_card,
            text="Mobile",
            font=("Arial", 12, "bold"),
            text_color="#0B1F4B",
        ).pack(anchor="w", padx=25, pady=(14, 3))
        mobile_entry = ctk.CTkEntry(
            form_card,
            placeholder_text="Mobile",
            width=320,
            height=38,
            corner_radius=8,
            border_width=2,
            border_color="#CBD5E1",
            fg_color="white",
            text_color="#1E293B",
        )
        mobile_entry.pack(padx=25, pady=(0, 20))
        mobile_entry.insert(0, mobile)

        # ----------------------------------------------------------
        # 13.5 حفظ التعديلات: بتبعت البيانات الجديدة للـ Backend وتحدث الجدول
        # ----------------------------------------------------------
        def save_changes():

            new_first = first_entry.get().strip()
            new_last = last_entry.get().strip()
            new_gender = gender_menu.get()
            new_mobile = mobile_entry.get().strip()

            success, message = update_student(
                student_id, new_first, new_last, new_gender, new_mobile
            )

            if success:
                messagebox.showinfo("Success", message)
                edit_window.destroy()
                load_students()
                selected_label.configure(text="No student selected")

            else:
                messagebox.showerror("Error", message)

        # ----------------------------------------------------------
        # 13.6 أزرار النافذة: Cancel لقفل النافذة و Save Changes للحفظ
        # ----------------------------------------------------------
        window_buttons = ctk.CTkFrame(edit_window, fg_color="transparent")
        window_buttons.pack(fill="x", padx=20, pady=(5, 20))
        window_buttons.grid_columnconfigure((0, 1), weight=1)

        cancel_button = ctk.CTkButton(
            window_buttons,
            text="Cancel",
            height=40,
            corner_radius=8,
            fg_color="white",
            hover_color="#F1F5F9",
            border_width=1,
            border_color="#CBD5E1",
            text_color="#0B1F4B",
            command=edit_window.destroy,
        )
        cancel_button.grid(row=0, column=0, padx=(0, 6), sticky="ew")

        save_button = ctk.CTkButton(
            window_buttons,
            text="Save Changes",
            height=40,
            corner_radius=8,
            fg_color="#0B1F4B",
            hover_color="#16306B",
            command=save_changes,
        )
        save_button.grid(row=0, column=1, padx=(6, 0), sticky="ew")

    edit_button.configure(command=edit_selected_student)

    # ==================================================================
    # 14. الـ Scrollbar الرأسي وربطه بالجدول
    # ==================================================================
    vertical_scrollbar = ctk.CTkScrollbar(
        table_frame, orientation="vertical", command=table.yview
    )

    table.configure(yscrollcommand=vertical_scrollbar.set)

    # ==================================================================
    # 15. عرض الجدول والـ Scrollbar على الشاشة
    # ==================================================================
    vertical_scrollbar.pack(side="right", fill="y", padx=(0, 6), pady=10)
    table.pack(side="left", fill="both", expand=True, padx=10, pady=10)
