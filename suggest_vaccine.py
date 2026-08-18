from tkinter import *

# ---------------- VACCINE DATA ----------------
vaccine_info = {
    "HPV Vaccine": {
        "year": "2006",
        "advantage": "Prevents cervical cancer and HPV infection",
        "disadvantage": "Mild fever, pain at injection site"
    },
    "Tetanus (TT)": {
        "year": "1924",
        "advantage": "Prevents tetanus infection (important in pregnancy)",
        "disadvantage": "Swelling or soreness"
    },
    "Hepatitis B": {
        "year": "1981",
        "advantage": "Protects liver from Hepatitis B virus",
        "disadvantage": "Mild fever, fatigue"
    },
    "Influenza Vaccine": {
        "year": "1945",
        "advantage": "Protects against seasonal flu",
        "disadvantage": "Needs yearly dose"
    }
}

# ---------------- FUNCTIONS ----------------
def suggest():
    result.delete(0, END)
    details_text.set("")

    try:
        age = int(age_text.get())
    except:
        result.insert(END, "Enter valid age")
        return

    preg = preg_text.get().lower()

    if 9 <= age <= 26:
        result.insert(END, "HPV Vaccine")

    if preg == "yes":
        result.insert(END, "Tetanus (TT)")

    if age > 18:
        result.insert(END, "Hepatitis B")

    if age > 40:
        result.insert(END, "Influenza Vaccine")


def show_details(event):
    try:
        selected = result.get(result.curselection())
    except:
        return

    info = vaccine_info.get(selected, None)

    if info:
        details_text.set(
            f"Vaccine: {selected}\n\n"
            f"Year Developed: {info['year']}\n\n"
            f"Advantages:\n{info['advantage']}\n\n"
            f"Disadvantages:\n{info['disadvantage']}"
        )

# ---------------- UI ----------------
window = Tk()
window.title("Suggest Vaccine")
window.geometry("350x400")

age_text = StringVar()
preg_text = StringVar()
details_text = StringVar()

Label(window, text="Age").grid(row=0, column=0, pady=5)
Entry(window, textvariable=age_text).grid(row=0, column=1)

Label(window, text="Pregnant (yes/no)").grid(row=1, column=0, pady=5)
Entry(window, textvariable=preg_text).grid(row=1, column=1)

Button(window, text="Suggest", command=suggest).grid(row=2, column=1, pady=10)

# Listbox for vaccines
result = Listbox(window, height=6, width=30)
result.grid(row=3, column=0, columnspan=2, pady=10)

# Bind click event
result.bind("<<ListboxSelect>>", show_details)

# Details section
Label(window, text="Vaccine Details", font=("Arial", 10, "bold")).grid(row=4, column=0, columnspan=2)

Label(window, textvariable=details_text, justify="left", wraplength=300).grid(row=5, column=0, columnspan=2)

window.mainloop()