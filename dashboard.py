import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import subprocess
import sys
import csv
import os

# -----------------------------
# FUNCTIONS
# -----------------------------

def register_student():
    subprocess.run(
        [sys.executable, "register.py"]
    )

def train_model():
    subprocess.run(
        [sys.executable, "train.py"]
    )

    messagebox.showinfo(
        "Success",
        "Training Completed Successfully"
    )

def start_attendance():
    subprocess.run(
        [sys.executable, "attendance_system.py"]
    )

# -----------------------------
# VIEW STUDENTS
# -----------------------------

def view_students():

    win = tk.Toplevel(root)

    win.title("Registered Students")

    win.geometry("700x400")

    tree = ttk.Treeview(
        win,
        columns=("ID", "Name"),
        show="headings"
    )

    tree.heading("ID", text="Student ID")
    tree.heading("Name", text="Student Name")

    tree.column("ID", width=150)
    tree.column("Name", width=400)

    tree.pack(
        fill="both",
        expand=True
    )

    try:

        with open(
            "students.csv",
            "r",
            newline=""
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                tree.insert(
                    "",
                    "end",
                    values=(
                        row["ID"],
                        row["Name"]
                    )
                )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )

# -----------------------------
# VIEW ATTENDANCE
# -----------------------------

def view_attendance():

    win = tk.Toplevel(root)

    win.title("Attendance Records")

    win.geometry("900x500")

    tree = ttk.Treeview(
        win,
        columns=(
            "ID",
            "Name",
            "Date",
            "Time"
        ),
        show="headings"
    )

    tree.heading("ID", text="ID")
    tree.heading("Name", text="Name")
    tree.heading("Date", text="Date")
    tree.heading("Time", text="Time")

    tree.pack(
        fill="both",
        expand=True
    )

    try:

        with open(
            "attendance/attendance.csv",
            "r",
            newline=""
        ) as file:

            reader = csv.reader(file)

            next(reader, None)

            for row in reader:

                if len(row) >= 4:

                    tree.insert(
                        "",
                        "end",
                        values=row
                    )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )

# -----------------------------
# DASHBOARD
# -----------------------------

root = tk.Tk()

root.title(
    "Face Recognition Attendance System"
)

root.geometry("900x650")

root.configure(
    bg="#f0f4f7"
)

title = tk.Label(
    root,
    text="FACE RECOGNITION ATTENDANCE SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#f0f4f7"
)

title.pack(pady=30)

subtitle = tk.Label(
    root,
    text="Python + OpenCV + LBPH",
    font=("Arial", 12),
    bg="#f0f4f7"
)

subtitle.pack()

button_frame = tk.Frame(
    root,
    bg="#f0f4f7"
)

button_frame.pack(pady=30)

btn_style = {
    "width": 30,
    "height": 2,
    "font": ("Arial", 12, "bold")
}

tk.Button(
    button_frame,
    text="Register Student",
    command=register_student,
    **btn_style
).pack(pady=10)

tk.Button(
    button_frame,
    text="Train Model",
    command=train_model,
    **btn_style
).pack(pady=10)

tk.Button(
    button_frame,
    text="Start Attendance",
    command=start_attendance,
    **btn_style
).pack(pady=10)

tk.Button(
    button_frame,
    text="View Students",
    command=view_students,
    **btn_style
).pack(pady=10)

tk.Button(
    button_frame,
    text="View Attendance",
    command=view_attendance,
    **btn_style
).pack(pady=10)

tk.Button(
    button_frame,
    text="Exit",
    command=root.destroy,
    **btn_style
).pack(pady=10)

footer = tk.Label(
    root,
    text="B.Tech CSE-AI&ML Project",
    font=("Arial", 10),
    bg="#f0f4f7"
)

footer.pack(side="bottom", pady=20)

root.mainloop()