from tkinter import *
from tkinter import ttk
import database

win = Toplevel()
win.title("View Patients")
win.geometry("600x400")

# ✅ Create Table
tree = ttk.Treeview(win, columns=("Name", "Age", "Pregnant", "Vaccine"), show="headings")

# Define headings
tree.heading("Name", text="Name")
tree.heading("Age", text="Age")
tree.heading("Pregnant", text="Pregnant")
tree.heading("Vaccine", text="Vaccine")

# Set column width
tree.column("Name", width=150)
tree.column("Age", width=80)
tree.column("Pregnant", width=100)
tree.column("Vaccine", width=150)

tree.pack(pady=20)

# ✅ Load Data Function
def load_data():
    for row in tree.get_children():
        tree.delete(row)

    for row in database.view():
        tree.insert("", END, values=(row[1], row[2], row[3], row[4]))

# Button
Button(win, text="Load Data", command=load_data).pack(pady=10)