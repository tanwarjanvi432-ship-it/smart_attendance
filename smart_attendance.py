import tkinter as tk
from tkinter import messagebox
import mysql.connector

# DB Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="@Mohit2006",
    database="smart_attendance_db"
)
cursor = db.cursor()

# LOGIN FUNCTION
def login():
    user = entry_user.get()
    pwd = entry_pass.get()

    query = "SELECT * FROM Users WHERE username=%s AND password=%s"
    cursor.execute(query, (user, pwd))
    result = cursor.fetchone()

    if result:
        messagebox.showinfo("Success", "Login Successful")
        login_window.destroy()
        main_window()
    else:
        messagebox.showerror("Error", "Invalid Login")

# MAIN WINDOW
def main_window():
    root = tk.Tk()
    root.title("Attendance System")
    root.geometry("400x500")

    def add_student():
        sid = entry_id.get()
        name = entry_name.get()
        course = entry_course.get()
        year = entry_year.get()

        cursor.execute("INSERT INTO Student VALUES (%s,%s,%s,%s)", (sid,name,course,year))
        db.commit()
        messagebox.showinfo("Success", "Student Added")
    def mark_attendance():
        try:
            sid = entry_id.get()
            subject = entry_subject.get()
            status = entry_status.get()

            cursor.execute("""INSERT INTO Attendance (student_id, subject_id, date, status)
                            VALUES (%s,%s,CURDATE(),%s)""",
                        (sid,subject,status))
            db.commit()

            messagebox.showinfo("Success", "Attendance Marked")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def view_data():
        cursor.execute("SELECT * FROM Student")
        data = cursor.fetchall()
        output.delete(1.0, tk.END)
        for row in data:
            output.insert(tk.END, str(row) + "\n")

    tk.Label(root, text="Student ID").pack()
    global entry_id
    entry_id = tk.Entry(root)
    entry_id.pack()

    tk.Label(root, text="Name").pack()
    global entry_name
    entry_name = tk.Entry(root)
    entry_name.pack()

    tk.Label(root, text="Course").pack()
    global entry_course
    entry_course = tk.Entry(root)
    entry_course.pack()

    tk.Label(root, text="Year").pack()
    global entry_year
    entry_year = tk.Entry(root)
    entry_year.pack()

    tk.Label(root, text="Subject ID").pack()
    global entry_subject
    entry_subject = tk.Entry(root)
    entry_subject.pack()

    tk.Label(root, text="Status").pack()
    global entry_status
    entry_status = tk.Entry(root)
    entry_status.pack()

    tk.Button(root, text="Add Student", command=add_student).pack(pady=5)
    tk.Button(root, text="Mark Attendance", command=mark_attendance).pack(pady=5)
    tk.Button(root, text="View Students", command=view_data).pack(pady=5)

    output = tk.Text(root, height=10)
    output.pack()

    root.mainloop()

# LOGIN WINDOW
login_window = tk.Tk()
login_window.title("Login")
login_window.geometry("300x200")

tk.Label(login_window, text="Username").pack()
entry_user = tk.Entry(login_window)
entry_user.pack()

tk.Label(login_window, text="Password").pack()
entry_pass = tk.Entry(login_window, show="*")
entry_pass.pack()

tk.Button(login_window, text="Login", command=login).pack(pady=10)

login_window.mainloop()