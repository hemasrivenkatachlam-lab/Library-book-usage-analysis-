import tkinter as tk
from tkinter import messagebox
import csv
import matplotlib.pyplot as plt

FILE_NAME = "library_data.csv"

# ---------------- LOGIN SYSTEM ----------------

def login():
    username = entry_user.get()
    password = entry_pass.get()

    if username == "admin" and password == "1234":
        messagebox.showinfo("Login", "Login Successful!")
        login_window.destroy()
        open_dashboard()
    else:
        messagebox.showerror("Login Failed", "Invalid Username or Password")


# ---------------- DATA STORAGE ----------------

def save_record():
    student = entry_student.get()
    book = entry_book.get()

    if student == "" or book == "":
        messagebox.showerror("Error", "Enter all fields")
        return

    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([student, book])

    messagebox.showinfo("Success", "Record Saved")

    entry_student.delete(0, tk.END)
    entry_book.delete(0, tk.END)


def load_data():
    records = []

    try:
        with open(FILE_NAME, "r") as f:
            reader = csv.reader(f)

            for row in reader:
                if len(row) >= 2:
                    records.append((row[0], row[1]))

    except FileNotFoundError:
        pass

    return records


# ---------------- DATA PROCESSING ----------------

def process_data(records):
    book_count = {}
    student_count = {}

    for student, book in records:
        book_count[book] = book_count.get(book, 0) + 1
        student_count[student] = student_count.get(student, 0) + 1

    return book_count, student_count


# ---------------- ANALYSIS ----------------

def statistical_analysis(book_count, student_count):
    if not book_count:
        return None

    most = max(book_count, key=book_count.get)
    least = min(book_count, key=book_count.get)
    total = sum(book_count.values())

    if len(student_count) > 0:
        avg = total / len(student_count)
    else:
        avg = 0

    return most, least, total, avg


def pattern_analysis(book_count):
    if not book_count:
        return None

    return max(book_count, key=book_count.get)


# ---------------- REPORT + GRAPH ----------------

def generate_report():
    records = load_data()

    book_count, student_count = process_data(records)

    stats = statistical_analysis(book_count, student_count)

    peak = pattern_analysis(book_count)

    if stats is None:
        messagebox.showinfo("Info", "No Data Found")
        return

    most, least, total, avg = stats

    report = (
        f"Most Borrowed Book: {most}\n"
        f"Least Borrowed Book: {least}\n"
        f"Total Borrowings: {total}\n"
        f"Average per Student: {avg:.2f}\n"
        f"Peak Book: {peak}"
    )

    messagebox.showinfo("Library Report", report)

    books = list(book_count.keys())
    counts = list(book_count.values())

    plt.figure()
    plt.bar(books, counts)
    plt.title("Book Borrow Count")
    plt.xlabel("Books")
    plt.ylabel("Count")
    plt.xticks(rotation=30)
    plt.show()

    plt.figure()
    plt.pie(counts, labels=books, autopct="%1.1f%%")
    plt.title("Book Distribution")
    plt.show()


def open_dashboard():
    global entry_student, entry_book

    dashboard = tk.Tk()
    dashboard.title("Library Dashboard")
    dashboard.geometry("400x350")

    tk.Label(
        dashboard,
        text="Library Book Analysis",
        font=("Arial", 16)
    ).pack(pady=10)

    tk.Label(dashboard, text="Student Name").pack()

    entry_student = tk.Entry(dashboard)
    entry_student.pack()

    tk.Label(dashboard, text="Book Name").pack()

    entry_book = tk.Entry(dashboard)
    entry_book.pack()

    tk.Button(
        dashboard,
        text="Save Record",
        command=save_record
    ).pack(pady=10)

    tk.Button(
        dashboard,
        text="Generate Report + Graph",
        command=generate_report
    ).pack(pady=5)

    dashboard.mainloop()


login_window = tk.Tk()
login_window.title("Login Page")
login_window.geometry("300x250")

tk.Label(
    login_window,
    text="Library Login",
    font=("Arial", 16)
).pack(pady=10)

tk.Label(login_window, text="Username").pack()

entry_user = tk.Entry(login_window)
entry_user.pack()

tk.Label(login_window, text="Password").pack()

entry_pass = tk.Entry(login_window, show="*")
entry_pass.pack()

tk.Button(
    login_window,
    text="Login",
    command=login
).pack(pady=10)

login_window.mainloop()
