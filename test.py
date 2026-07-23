import tkinter as tk

root = tk.Tk()
root.title("Password Strength Analyzer")
root.geometry("500x300")

label = tk.Label(
    root,
    text="Tkinter is Working!",
    font=("Arial", 18, "bold")
)

label.pack(pady=100)

root.mainloop()