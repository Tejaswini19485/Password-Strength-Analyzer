import tkinter as tk
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import random
import string
import csv
from datetime import datetime
def toggle_password():
    if password_entry.cget("show") == "*":
        password_entry.config(show="")
        show_button.config(text="Hide")
    else:
        password_entry.config(show="*")
        show_button.config(text="Show")
root = tk.Tk()
root.title("Password Strength Analyzer")
root.geometry("850x650")
root.configure(bg="#1E1E2F")
root.resizable(False, False)

# Load lock image
lock_image = Image.open("lock.png")
lock_image = lock_image.resize((100,100))

lock_photo = ImageTk.PhotoImage(lock_image)

lock_label = tk.Label(
    root,
    image=lock_photo,
    bg="#1E1E2F"   # Match the window background
)

lock_label.pack(pady=10)

style = ttk.Style()

style.theme_use("default")

style.configure(
    "red.Horizontal.TProgressbar",
    troughcolor="#444444",
    background="red"
)

style.configure(
    "orange.Horizontal.TProgressbar",
    troughcolor="#444444",
    background="orange"
)

style.configure(
    "green.Horizontal.TProgressbar",
    troughcolor="#444444",
    background="green"
)
title = tk.Label(
    root,
    text="🔐 Password Strength Analyzer",
    font=("Arial", 24, "bold"),
    bg="#1E1E2F",
    fg="#00E5FF",
)
title.pack(pady=20)
date_time_label = tk.Label(
    root,
    text="",
    font=("Arial", 12, "bold"),
    bg="#1E1E2F",
    fg="#FFD54F"
)
date_time_label.pack(pady=5)

password_label = tk.Label(
    root,
    text="Enter Password",
    font=("Arial",14),
    bg="#1E1E2F",
    fg="white"
)
password_label.pack()
password_frame = tk.Frame(
    root,
    bg="#1E1E2F"
)
password_frame.pack(pady=10)

password_entry = tk.Entry(
    password_frame,
    width=35,
    font=("Arial",14),
    show="*"
)

password_entry.pack(side=tk.LEFT, padx=(0,5))
show_button = tk.Button(
    password_frame,
    text="Show",
    font=("Arial",10),
    command=toggle_password
)

show_button.pack(side=tk.LEFT)
length_label = tk.Label(
    root,
    text="Password Length",
    font=("Arial",12,"bold"),
    bg="#1E1E2F",
    fg="white"
)

length_label.pack(pady=(10,5))
length_var = tk.StringVar(value="12")

length_menu = tk.OptionMenu(
    root,
    length_var,
    "8",
    "10",
    "12",
    "16",
    "20"
)

length_menu.config(
    font=("Arial",11),
    width=8
)

length_menu.pack(pady=5)


# Live password strength checking
password_entry.bind("<KeyRelease>", lambda event: analyze_password())


# Show / Hide Password
show_var = tk.BooleanVar()

def toggle_password():
    if show_var.get():
        password_entry.config(show="")
    else:
        password_entry.config(show="*")
def clear_fields():
    password_entry.delete(0, tk.END)

    strength_label.config(text="Strength :")
    score_label.config(text="Score :")
    crack_time_label.config(text="Estimated Crack Time :")
    progress["value"] = 0

    show_button.config(text="Show")
    password_entry.config(show="*")

# Password Analyzer Function
common_passwords = [
    "123456",
    "123456789",
    "password",
    "admin",
    "qwerty",
    "welcome",
    "abc123",
    "password123"
]

def analyze_password():
    password = password_entry.get()

    if password.lower() in common_passwords:
        messagebox.showwarning(
            "Weak Password",
            "This is a commonly used password.\nPlease choose a stronger password."
        )
        return
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 20
    else:
        suggestions.append("Use at least 8 characters")

    if any(c.isupper() for c in password):
        score += 20
    else:
        suggestions.append("❌ Missing Uppercase Letter")

    if any(c.islower() for c in password):
        score += 20
    else:
        suggestions.append("❌ Missing Lowercase Letter")

    if any(c.isdigit() for c in password):
        score += 20
    else:
        suggestions.append("❌ Missing Number")

    if any(c in "!@#$%^&*" for c in password):
        score += 20
    else:
        suggestions.append("❌ Missing Special Character")
    progress["value"] = score

    score_label.config(
        text=f"Score : {score}/100"
    )
    if score <= 40:
        strength = "Weak"
        strength_label.config(
            text="Strength : Weak",
            fg="red"
        )
        progress.config(style="red.Horizontal.TProgressbar")
        crack_time = "⚠ Instantly"

    elif score <= 80:
        strength = "Medium"
        strength_label.config(
            text="Strength : Medium",
            fg="orange"
        )
        progress.config(style="orange.Horizontal.TProgressbar")
        crack_time = "⏳ Few Days"

    else:
        strength = "Strong"
        strength_label.config(
            text="Strength : Strong",
            fg="green"
        )
        progress.config(style="green.Horizontal.TProgressbar")
        crack_time = "🛡 Several Years"
    crack_time_label.config(
        text="Estimated Crack Time : " + crack_time
    )
    if suggestions:
        suggestion_label.config(
            text="\n".join(suggestions)
        )
    else:
        suggestion_label.config(
            text="Password is Strong!"
        )
    save_history(
        password,
        score,
        strength
    )
def export_report():

    password = password_entry.get()

    score = score_label.cget("text")

    strength = strength_label.cget("text")

    crack_time = crack_time_label.cget("text")

    suggestions = suggestion_label.cget("text")

    date = datetime.now().strftime("%d-%m-%Y")

    time = datetime.now().strftime("%I:%M:%S %p")

    with open("Password_Report.txt", "w") as file:

        file.write("=" * 50 + "\n")
        file.write("      PASSWORD STRENGTH ANALYZER\n")
        file.write("=" * 50 + "\n\n")

        file.write(f"Date : {date}\n")
        file.write(f"Time : {time}\n\n")

        file.write("-" * 50 + "\n")
        file.write("Password\n")
        file.write("-" * 50 + "\n")
        file.write(f"Password : {password}\n\n")

        file.write("-" * 50 + "\n")
        file.write("Analysis Result\n")
        file.write("-" * 50 + "\n")
        file.write(f"{strength}\n")
        file.write(f"{score}\n")
        file.write(f"{crack_time}\n\n")

        file.write("-" * 50 + "\n")
        file.write("Suggestions\n")
        file.write("-" * 50 + "\n")
        file.write(f"{suggestions}\n\n")

        file.write("=" * 50 + "\n")
        file.write("Developed By:\n")
        file.write("M. Tejaswini\n")
        file.write("Department of CSE\n")
        file.write("Malla Reddy Engineering College for Women\n")
        file.write("=" * 50 + "\n")

    messagebox.showinfo(
        "Report",
        "Report Exported Successfully!"
    )
def update_datetime():

    current_time = datetime.now().strftime(
        "Date : %d-%m-%Y    Time : %I:%M:%S %p"
    )

    date_time_label.config(text=current_time)

    root.after(1000, update_datetime)
def generate_password():

    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    length = int(length_var.get())


    password = "".join(random.choice(characters) for i in range(length))

    password_entry.delete(0, tk.END)

    password_entry.insert(0, password)

    analyze_password()

def about():

    messagebox.showinfo(
        "About Password Strength Analyzer",
        "🔐 Password Strength Analyzer\n\n"
        "Version : 1.0\n\n"
        "Features:\n"
        "• Password Strength Analysis\n"
        "• Password Generator\n"
        "• Copy Password\n"
        "• Export Report\n"
        "• Show/Hide Password\n"
        "• Password Length Selector\n\n"
        "Developed By:\n"
        "M. Tejaswini\n"
        "Department of Computer Science & Engineering\n"
        "Malla Reddy Engineering College for Women"
    )

def clear_fields():

    password_entry.delete(0, tk.END)

    progress["value"] = 0

    strength_label.config(
        text="Strength :",
        fg="white"
    )

    score_label.config(
        text="Score :"
    )

    crack_time_label.config(
        text="Estimated Crack Time :"
    )

    suggestion_label.config(
        text="Suggestions will appear here."
    )
def copy_password():

    password = password_entry.get()

    if password == "":
        messagebox.showwarning(
            "Warning",
            "No password to copy!"
        )
        return

    root.clipboard_clear()

    root.clipboard_append(password)

    messagebox.showinfo(
        "Success",
        "✅ Password copied successfully!"
    )

def save_history(password, score, strength):

    date = datetime.now().strftime("%d-%m-%Y")
    time = datetime.now().strftime("%I:%M:%S %p")

    with open("password_history.csv", "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            password,
            score,
            strength,
            date,
            time
        ])
# Progress Bar
progress = ttk.Progressbar(
    root,
    length=400,
    mode="determinate",
    style="red.Horizontal.TProgressbar"
)
progress.pack(pady=20)
strength_label = tk.Label(
    root,
    text="Strength :",
    font=("Arial",16,"bold"),
    bg="#1E1E2F",
    fg="white"
)
strength_label.pack()
score_label = tk.Label(
    root,
    text="Score :",
    font=("Arial",14),
    bg="#1E1E2F",
    fg="white"
)
score_label.pack()
crack_time_label = tk.Label(
    root,
    text="Estimated Crack Time :",
    font=("Arial",14,"bold"),
    bg="#1E1E2F",
    fg="#FFD54F"
)
crack_time_label.pack(pady=5)

suggestion_label = tk.Label(
    root,
    text="Suggestions will appear here.",
    justify="left",
    font=("Arial",12),
    bg="#1E1E2F",
    fg="white"
)
suggestion_label.pack(pady=15)
rules = tk.Label(
    root,
    text="""
Password Rules

✔ Minimum 8 Characters
✔ One Uppercase Letter
✔ One Lowercase Letter
✔ One Number
✔ One Special Character
""",
    justify="left",
    font=("Arial",11),
    bg="#1E1E2F",
    fg="white"
)
rules.pack()
# Buttons
button_frame = tk.Frame(
    root,
    bg="#1E1E2F"
)

button_frame.pack(pady=20)
check_btn = tk.Button(
    button_frame,
    text="Check Password",
    width=18,
    bg="#3498DB",
    fg="white",
    command=analyze_password
)

check_btn.pack(side=tk.LEFT, padx=10)

clear_button = tk.Button(
    button_frame,
    text="🗑 Clear",
    width=18,
    bg="#E74C3C",
    fg="white",
    command=clear_fields
)

clear_button.pack(side=tk.LEFT, padx=10)

copy_btn = tk.Button(
    button_frame,
    text="Copy Password",
    width=15,
    bg="#27AE60",
    fg="white",
    command=copy_password
)

copy_btn.pack(side=tk.LEFT, padx=10)
generate_btn = tk.Button(
    button_frame,
    text="Generate Password",
    width=18,
    bg="#9C27B0",
    fg="white",
    command=generate_password
)

generate_btn.pack(side=tk.LEFT, padx=10)
export_btn = tk.Button(
    button_frame,
    text="📄 Export Report",
    width=18,
    bg="#8E44AD",
    fg="white",
    command=export_report
)

export_btn.pack(side=tk.LEFT, padx=10, pady=10)
footer = tk.Label(
    root,
    text="Developed by M. Tejaswini | Department of CSE | Malla Reddy Engineering College for Women",
    font=("Arial", 10),
    bg="#1E1E2F",
    fg="#B0BEC5"
)
footer.pack(side="bottom", pady=10)
menu_bar = tk.Menu(root)

# File Menu
file_menu = tk.Menu(menu_bar, tearoff=0)

file_menu.add_command(
    label="Export Report",
    command=export_report
)

file_menu.add_separator()

file_menu.add_command(
    label="Exit",
    command=root.quit
)

menu_bar.add_cascade(
    label="File",
    menu=file_menu
)

# Help Menu
help_menu = tk.Menu(menu_bar, tearoff=0)

help_menu.add_command(
    label="About",
    command=about
)

menu_bar.add_cascade(
    label="Help",
    menu=help_menu
)

root.config(menu=menu_bar)
update_datetime()
def about():

    messagebox.showinfo(
        "About",
        "Password Strength Analyzer\n\n"
        "Version : 1.0\n\n"
        "Developed by:\n"
        "M. Tejaswini\n\n"
        "Department of CSE\n"
        "Malla Reddy Engineering College for Women"
    )
    menu_bar = tk.Menu(root)
    file_menu = tk.Menu(menu_bar, tearoff=0)
    file_menu.add_command(label="Export Report", command=export_report)
    file_menu.add_separator()
    file_menu.add_command(label="Clear", command=clear_fields)
    file_menu.add_separator()
    file_menu.add_command(label="Exit", command=root.quit)
    menu_bar.add_cascade(label="File", menu=file_menu)

    help_menu = tk.Menu(menu_bar, tearoff=0)
    help_menu.add_command(label="About", command=about)
    menu_bar.add_cascade(label="Help", menu=help_menu)
    root.config(menu=menu_bar)
    root.bind("<Return>", lambda event: analyze_password())

    root.bind("<Control-l>", lambda event: clear_fields())

    root.bind("<Control-g>", lambda event: generate_password())

    root.bind("<Control-c>", lambda event: copy_password())
status_bar = tk.Label(
    root,
    text="Ready",
    bd=1,
    relief=tk.SUNKEN,
    anchor=tk.W,
    bg="#2C3E50",
    fg="white",
    font=("Arial", 10)
)

status_bar.pack(side=tk.BOTTOM, fill=tk.X)
root.mainloop()