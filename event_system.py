import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk

# Database Setup
conn = sqlite3.connect("event.db")
cursor = conn.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS events (
                    event_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT, date TEXT, venue TEXT)""")

cursor.execute("""CREATE TABLE IF NOT EXISTS participants (
                    part_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_name TEXT,student_mobile TEXT, event_id INTEGER,
                    FOREIGN KEY(event_id) REFERENCES events(event_id))""")
conn.commit()

# Functions
def add_event():
    name = event_name.get()
    date = event_date.get()
    venue = event_venue.get()
    if name and date and venue:
        cursor.execute("INSERT INTO events (name, date, venue) VALUES (?, ?, ?)", 
                       (name, date, venue))
        conn.commit()
        messagebox.showinfo("Success", "Event added successfully!")
        event_name.set(""); event_date.set(""); event_venue.set("")
        load_events()
    else:
        messagebox.showwarning("Input Error", "All fields are required!")

def load_events():
    event_list.delete(*event_list.get_children())
    cursor.execute("SELECT * FROM events")
    for row in cursor.fetchall():
        event_list.insert("", "end", values=row)

def register_student():
    selected = event_list.selection()
    if not selected:
        messagebox.showwarning("Error", "Please select an event!")
        return
    event_id = event_list.item(selected[0])['values'][0]
    student = student_name.get()
    mobile = student_mobile.get()
    if student:
        cursor.execute("INSERT INTO participants (student_name,student_mobile, event_id) VALUES (?,?,?)", 
                       (student,mobile, event_id))
        conn.commit()
        messagebox.showinfo("Success", f"{student} registered successfully!")
        student_name.set(""),student_mobile.set("")
    else:
        messagebox.showwarning("Error", "Enter student name! & Mobile Number!")

def view_participants():
    selected = event_list.selection()
    if not selected:
        messagebox.showwarning("Error", "Please select an event!")
        return
    event_id = event_list.item(selected[0])['values'][0]
    cursor.execute("SELECT student_name,student_mobile FROM participants WHERE event_id=?", (event_id,))
    participants = cursor.fetchall()
    if participants:
        names = "\n".join([f"{p[0]} - {p[1]}" for p in participants])
       # mobileno= "\n".join([q[1] for q in participants])
        messagebox.showinfo("Participants", names)
    else:
        messagebox.showinfo("Participants", "No participants yet.")

# GUI Setup
root = tk.Tk()
root.title("College Event Management System")
root.geometry("650x500")

# Event Frame
frame1 = tk.LabelFrame(root, text="Add New Event", padx=10, pady=10)
frame1.pack(fill="x", padx=10, pady=5)

event_name = tk.StringVar()
event_date = tk.StringVar()
event_venue = tk.StringVar()

tk.Label(frame1, text="Event Name").grid(row=0, column=0, padx=5, pady=5)
tk.Entry(frame1, textvariable=event_name).grid(row=0, column=1, padx=5, pady=5)
tk.Label(frame1, text="Date").grid(row=0, column=2, padx=5, pady=5)
tk.Entry(frame1, textvariable=event_date).grid(row=0, column=3, padx=5, pady=5)
tk.Label(frame1, text="Venue").grid(row=0, column=4, padx=5, pady=5)
tk.Entry(frame1, textvariable=event_venue).grid(row=0, column=5, padx=5, pady=5)

tk.Button(frame1, text="Add Event", command=add_event).grid(row=0, column=6, padx=10)

# Event List
frame2 = tk.LabelFrame(root, text="Available Events", padx=10, pady=10)
frame2.pack(fill="both", expand=True, padx=10, pady=5)

cols = ("ID", "Name", "Date", "Venue")
event_list = ttk.Treeview(frame2, columns=cols, show="headings")
for col in cols:
    event_list.heading(col, text=col)
    event_list.column(col, width=120)
event_list.pack(fill="both", expand=True)

# Student Registration
frame3 = tk.LabelFrame(root, text="Student Registration", padx=10, pady=10)
frame3.pack(fill="x", padx=10, pady=5)

student_name = tk.StringVar()
student_mobile = tk.StringVar()
tk.Label(frame3, text="Student Name").grid(row=0, column=0, padx=5, pady=5)
tk.Entry(frame3, textvariable=student_name).grid(row=0, column=1, padx=5, pady=5)
tk.Label(frame3, text="Mobile").grid(row=0, column=2, padx=5, pady=5)
tk.Entry(frame3, textvariable=student_mobile).grid(row=0, column=3, padx=5, pady=5)
tk.Button(frame3, text="Register Student", command=register_student).grid(row=0, column=4, padx=10)
tk.Button(frame3, text="View Participants", command=view_participants).grid(row=0, column=5, padx=10)

load_events()
root.mainloop()
