import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

FILENAME = "students.csv"

def load_data():
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, newline='') as f:
        reader = csv.reader(f)
        next(reader, None)
        return list(reader)

def save_data(data):
    with open(FILENAME, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Roll No", "Name", "Class", "Punjabi", "Hindi", "English", "Math", "Physics"])
        writer.writerows(data)

def run_app():
    root = tk.Tk()
    root.title("Student Management System")
    root.geometry("1150x650")
    root.configure(bg="#e6f2ff")

    header = tk.Label(root, text="📚 Student Management System", font=("Arial", 20, "bold"), bg="#004aad", fg="white", pady=10)
    header.pack(fill=tk.X)

    menu_frame = tk.Frame(root, bg="#e6f2ff", pady=10)
    menu_frame.pack()

    content_frame = tk.Frame(root, bg="#f4f9ff", relief=tk.GROOVE, bd=2)
    content_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

    def clear_content():
        for widget in content_frame.winfo_children():
            widget.destroy()

    def create_label_entry(parent, text, row, col):
        label = tk.Label(parent, text=text, font=("Arial", 10), bg="#f4f9ff")
        label.grid(row=row, column=col, padx=5, pady=5)
        entry = tk.Entry(parent, font=("Arial", 10))
        entry.grid(row=row, column=col+1, padx=5, pady=5)
        return entry

    def add_student_ui():
        clear_content()
        tk.Label(content_frame, text="Add Student", font=("Arial", 14, "bold"), bg="#f4f9ff").pack()
        form = tk.Frame(content_frame, bg="#f4f9ff")
        form.pack(pady=10)

        roll = create_label_entry(form, "Roll No", 0, 0)
        name = create_label_entry(form, "Name", 0, 2)
        cls = create_label_entry(form, "Class", 1, 0)
        sub1 = create_label_entry(form, "Punjabi", 1, 2)
        sub2 = create_label_entry(form, "Hindi", 2, 0)
        sub3 = create_label_entry(form, "English", 2, 2)
        sub4 = create_label_entry(form, "Math", 3, 0)
        sub5 = create_label_entry(form, "Physics", 3, 2)

        def add_now():
            values = [roll.get(), name.get(), cls.get(), sub1.get(), sub2.get(), sub3.get(), sub4.get(), sub5.get()]
            if not all(values):
                messagebox.showerror("Error", "All fields required")
                return
            try:
                list(map(int, values[3:]))
            except:
                messagebox.showerror("Error", "Marks must be numbers")
                return
            data = load_data()
            for s in data:
                if s[0] == values[0]:
                    messagebox.showerror("Error", "Roll No already exists")
                    return
            data.append(values)
            save_data(data)
            messagebox.showinfo("Success", "Student added")

        tk.Button(form, text="Add", command=add_now, bg="#004aad", fg="white", font=("Arial", 10, "bold")).grid(row=4, column=1, pady=10)
        form.bind_all('<Return>', lambda e: add_now())

    def update_student_ui():
        clear_content()
        tk.Label(content_frame, text="Update Student", font=("Arial", 14, "bold"), bg="#f4f9ff").pack()
        form = tk.Frame(content_frame, bg="#f4f9ff")
        form.pack(pady=10)
        roll = create_label_entry(form, "Enter Roll No", 0, 0)

        def fetch_student():
            student = None
            for s in load_data():
                if s[0] == roll.get():
                    student = s
                    break
            if not student:
                messagebox.showerror("Error", "Student not found")
                return
            roll.configure(state='disabled')
            name = create_label_entry(form, "Name", 1, 0)
            name.insert(0, student[1])
            cls = create_label_entry(form, "Class", 1, 2)
            cls.insert(0, student[2])
            sub1 = create_label_entry(form, "Punjabi", 2, 0)
            sub1.insert(0, student[3])
            sub2 = create_label_entry(form, "Hindi", 2, 2)
            sub2.insert(0, student[4])
            sub3 = create_label_entry(form, "English", 3, 0)
            sub3.insert(0, student[5])
            sub4 = create_label_entry(form, "Math", 3, 2)
            sub4.insert(0, student[6])
            sub5 = create_label_entry(form, "Physics", 4, 0)
            sub5.insert(0, student[7])

            def update_now():
                data = load_data()
                for i in range(len(data)):
                    if data[i][0] == roll.get():
                        data[i][1] = name.get() or data[i][1]
                        data[i][2] = cls.get() or data[i][2]
                        data[i][3] = sub1.get() or data[i][3]
                        data[i][4] = sub2.get() or data[i][4]
                        data[i][5] = sub3.get() or data[i][5]
                        data[i][6] = sub4.get() or data[i][6]
                        data[i][7] = sub5.get() or data[i][7]
                        break
                save_data(data)
                messagebox.showinfo("Success", "Student updated")

            tk.Button(form, text="Update", command=update_now, bg="green", fg="white", font=("Arial", 10, "bold")).grid(row=5, column=1, pady=10)
            form.bind_all('<Return>', lambda e: update_now())

        tk.Button(form, text="Fetch", command=fetch_student, bg="#004aad", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=2, padx=5)
        form.bind_all('<Return>', lambda e: fetch_student())

    def delete_student_ui():
        clear_content()
        tk.Label(content_frame, text="Delete Student", font=("Arial", 14, "bold"), bg="#f4f9ff").pack()
        form = tk.Frame(content_frame, bg="#f4f9ff")
        form.pack(pady=10)
        roll = create_label_entry(form, "Enter Roll No", 0, 0)

        def delete_now():
            data = load_data()
            new_data = [s for s in data if s[0] != roll.get()]
            save_data(new_data)
            messagebox.showinfo("Deleted", "Student deleted")

        tk.Button(form, text="Delete", command=delete_now, bg="red", fg="white", font=("Arial", 10, "bold")).grid(row=1, column=1, pady=10)
        form.bind_all('<Return>', lambda e: delete_now())

    def search_student_ui():
        clear_content()
        tk.Label(content_frame, text="Search Student", font=("Arial", 14, "bold"), bg="#f4f9ff").pack()
        form = tk.Frame(content_frame, bg="#f4f9ff")
        form.pack(pady=10)
        roll = create_label_entry(form, "Enter Roll No", 0, 0)

        def search_now():
            found = None
            for s in load_data():
                if s[0] == roll.get():
                    found = s
                    break
            if not found:
                messagebox.showinfo("Not Found", "Student not found")
                return
            result = tk.Frame(content_frame, bg="#f4f9ff")
            result.pack(pady=10)
            info = f"Name: {found[1]}\nClass: {found[2]}\nRoll No: {found[0]}"
            tk.Label(result, text=info, font=("Arial", 12), bg="#f4f9ff", justify="left").pack(anchor="w")

        tk.Button(form, text="Search", command=search_now, bg="#004aad", fg="white", font=("Arial", 10, "bold")).grid(row=1, column=1, pady=10)
        form.bind_all('<Return>', lambda e: search_now())

    def show_all_ui():
        clear_content()
        tk.Label(content_frame, text="All Student Records", font=("Arial", 14, "bold"), bg="#f4f9ff").pack()
        columns = ("Roll No", "Name", "Class", "Punjabi", "Hindi", "English", "Math", "Physics", "Result")
        tree = ttk.Treeview(content_frame, columns=columns, show='headings')
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120 if col == "Result" else 100, anchor=tk.CENTER)
        tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        for s in load_data():
            marks = list(map(int, s[3:]))
            total = sum(marks)
            percent = total / 5
            grade = "A" if percent >= 80 else "B" if percent >= 60 else "C" if percent >= 40 else "Fail"
            result_info = f"{total}, {percent:.2f}%, {grade}"
            tree.insert("", tk.END, values=(s[0], s[1], s[2], s[3], s[4], s[5], s[6], s[7], result_info))

    def show_result_ui():
        clear_content()
        tk.Label(content_frame, text="Student Result", font=("Arial", 14, "bold"), bg="#f4f9ff").pack()
        form = tk.Frame(content_frame, bg="#f4f9ff")
        form.pack(pady=10)
        roll = create_label_entry(form, "Enter Roll No", 0, 0)

        def show_now():
            found = None
            for s in load_data():
                if s[0] == roll.get():
                    found = s
                    break
            if not found:
                messagebox.showinfo("Not Found", "Student not found")
                return
            result = tk.Frame(content_frame, bg="#f4f9ff")
            result.pack(pady=10)
            marks = list(map(int, found[3:]))
            total = sum(marks)
            percent = total / 5
            grade = "A" if percent >= 80 else "B" if percent >= 60 else "C" if percent >= 40 else "Fail"
            subjects = ["Punjabi", "Hindi", "English", "Math", "Physics"]
            tk.Label(result, text=f"Name: {found[1]}", font=("Arial", 12, "bold"), bg="#f4f9ff").pack(anchor="w")
            for i, subject in enumerate(subjects):
                tk.Label(result, text=f"{subject}: {marks[i]}", font=("Arial", 12), bg="#f4f9ff").pack(anchor="w")
            tk.Label(result, text=f"Total: {total}", font=("Arial", 12), bg="#f4f9ff").pack(anchor="w")
            tk.Label(result, text=f"Percentage: {percent:.2f}%", font=("Arial", 12), bg="#f4f9ff").pack(anchor="w")
            tk.Label(result, text=f"Grade: {grade}", font=("Arial", 12), bg="#f4f9ff").pack(anchor="w")

        tk.Button(form, text="Show Result", command=show_now, bg="#004aad", fg="white", font=("Arial", 10, "bold")).grid(row=1, column=1, pady=10)
        form.bind_all('<Return>', lambda e: show_now())

    def menu_btn(text, command):
        return tk.Button(menu_frame, text=text, command=command, width=15, bg="#004aad", fg="white", font=("Arial", 10, "bold"))

    menu_btn("Add Student", add_student_ui).pack(side=tk.LEFT, padx=10)
    menu_btn("Update", update_student_ui).pack(side=tk.LEFT, padx=10)
    menu_btn("Delete", delete_student_ui).pack(side=tk.LEFT, padx=10)
    menu_btn("Search", search_student_ui).pack(side=tk.LEFT, padx=10)
    menu_btn("Show All", show_all_ui).pack(side=tk.LEFT, padx=10)
    menu_btn("Result", show_result_ui).pack(side=tk.LEFT, padx=10)

    root.mainloop()

def login_screen():
    login_win = tk.Tk()
    login_win.title("Login")
    login_win.geometry("300x200")
    login_win.configure(bg="#e6f2ff")
    tk.Label(login_win, text="Login", font=("Arial", 16, "bold"), bg="#004aad", fg="white").pack(fill=tk.X, pady=10)
    tk.Label(login_win, text="Username", bg="#e6f2ff").pack(pady=5)
    username = tk.Entry(login_win)
    username.pack()
    tk.Label(login_win, text="Password", bg="#e6f2ff").pack(pady=5)
    password = tk.Entry(login_win, show="*")
    password.pack()

    def login():
        if username.get() == "Akhilesh" and password.get() == "1234":
            login_win.destroy()
            run_app()
        else:
            messagebox.showerror("Login Failed", "Invalid credentials")

    tk.Button(login_win, text="Login", command=login, bg="#004aad", fg="white", font=("Arial", 10, "bold")).pack(pady=15)
    login_win.bind('<Return>', lambda e: login())
    login_win.mainloop()

login_screen()
