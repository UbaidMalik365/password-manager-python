from tkinter import *
from tkinter import messagebox
import sqlite3
import random
import string
import pyperclip

from encryption import encrypt_password

# ---------------- PASSWORD GENERATOR ---------------- #

def generate_password():
    characters = string.ascii_letters + string.digits + "!@#$%^&*"

    password = ''.join(random.choice(characters) for _ in range(14))

    password_entry.delete(0, END)
    password_entry.insert(0, password)

    pyperclip.copy(password)

# ---------------- SAVE PASSWORD ---------------- #

def save_password():

    website = website_entry.get()
    username = username_entry.get()
    password = password_entry.get()

    if website == "" or username == "" or password == "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    encrypted_password = encrypt_password(password)

    conn = sqlite3.connect("passwords.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO passwords (website, username, password) VALUES (?, ?, ?)",
        (website, username, encrypted_password)
    )

    conn.commit()
    conn.close()

    messagebox.showinfo("Success", "Password Saved Successfully")

    website_entry.delete(0, END)
    username_entry.delete(0, END)
    password_entry.delete(0, END)

# ---------------- SHOW / HIDE PASSWORD ---------------- #

def toggle_password():

    if password_entry.cget('show') == '*':
        password_entry.config(show='')
        show_button.config(text='Hide')
    else:
        password_entry.config(show='*')
        show_button.config(text='Show')

# ---------------- UI ---------------- #

window = Tk()
window.title("Secure Password Manager")
window.geometry("500x500")
window.config(bg="#1E1E2F")
window.resizable(False, False)

# ---------------- HEADING ---------------- #

heading = Label(
    text="Password Manager",
    font=("Arial", 24, "bold"),
    bg="#1E1E2F",
    fg="white"
)
heading.pack(pady=20)

# ---------------- FRAME ---------------- #

frame = Frame(window, bg="#2C2C3E", padx=20, pady=20)
frame.pack(pady=10)

# ---------------- WEBSITE ---------------- #

website_label = Label(
    frame,
    text="Website",
    font=("Arial", 12, "bold"),
    bg="#2C2C3E",
    fg="white"
)
website_label.grid(row=0, column=0, sticky="w", pady=10)

website_entry = Entry(
    frame,
    width=35,
    font=("Arial", 12),
    bd=0
)
website_entry.grid(row=1, column=0, columnspan=2, pady=5, ipady=8)

# ---------------- USERNAME ---------------- #

username_label = Label(
    frame,
    text="Username / Email",
    font=("Arial", 12, "bold"),
    bg="#2C2C3E",
    fg="white"
)
username_label.grid(row=2, column=0, sticky="w", pady=10)

username_entry = Entry(
    frame,
    width=35,
    font=("Arial", 12),
    bd=0
)
username_entry.grid(row=3, column=0, columnspan=2, pady=5, ipady=8)

# ---------------- PASSWORD ---------------- #

password_label = Label(
    frame,
    text="Password",
    font=("Arial", 12, "bold"),
    bg="#2C2C3E",
    fg="white"
)
password_label.grid(row=4, column=0, sticky="w", pady=10)

password_entry = Entry(
    frame,
    width=27,
    font=("Arial", 12),
    bd=0,
    show="*"
)
password_entry.grid(row=5, column=0, pady=5, ipady=8)

show_button = Button(
    frame,
    text="Show",
    command=toggle_password,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 10, "bold"),
    width=8,
    bd=0,
    cursor="hand2"
)
show_button.grid(row=5, column=1, padx=10)

# ---------------- BUTTONS ---------------- #

button_frame = Frame(window, bg="#1E1E2F")
button_frame.pack(pady=25)

password_button = Button(
    button_frame,
    text="Generate Password",
    command=generate_password,
    bg="#2196F3",
    fg="white",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=10,
    bd=0,
    cursor="hand2"
)
password_button.grid(row=0, column=0, padx=10)

save_button = Button(
    button_frame,
    text="Save Password",
    command=save_password,
    bg="#FF9800",
    fg="white",
    font=("Arial", 12, "bold"),
    padx=20,
    pady=10,
    bd=0,
    cursor="hand2"
)
save_button.grid(row=0, column=1, padx=10)

# ---------------- FOOTER ---------------- #

footer = Label(
    text="Secure Credential Storage System",
    font=("Arial", 10),
    bg="#1E1E2F",
    fg="lightgray"
)
footer.pack(side=BOTTOM, pady=15)

window.mainloop()
