from tkinter import *
from tkinter import messagebox
import database

win = Toplevel()
win.title("Add Patient")
win.geometry("300x300")

Label(win, text="Name").pack()
name_text = StringVar()
Entry(win, textvariable=name_text).pack()

Label(win, text="Age").pack()
age_text = StringVar()
Entry(win, textvariable=age_text).pack()

Label(win, text="Pregnant").pack()
pregnant_text = StringVar()
pregnant_text.set("No")
OptionMenu(win, pregnant_text, "Yes", "No").pack()

Label(win, text="Gender").pack()
gender_text = StringVar()
gender_text.set("Female")
OptionMenu(win, gender_text, "Female", "Male").pack()

# ✅ Vaccine Dropdown
Label(win, text="Select Vaccine").pack()
vaccine_list = ["HPV", "COVID-19", "Tetanus", "Rubella", "Hepatitis B"]
vaccine_text = StringVar()
vaccine_text.set(vaccine_list[0])
OptionMenu(win, vaccine_text, *vaccine_list).pack()


def add_data():
    if gender_text.get().strip().lower() != "female":
        messagebox.showerror(
            "Invalid Gender",
            "Only female records can be saved. This record was not saved."
        )
        return

    try:
        database.insert(
            name_text.get(),
            age_text.get(),
            pregnant_text.get(),
            vaccine_text.get(),
            gender_text.get()
        )
        messagebox.showinfo("Success", "Patient added successfully.")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save: {str(e)}")


Button(win, text="Save", command=add_data).pack(pady=10)