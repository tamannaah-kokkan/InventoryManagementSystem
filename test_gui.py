import tkinter as tk

root = tk.Tk()
root.title("Inventory Management System")
root.geometry("500x300")

label = tk.Label(
    root,
    text="Inventory Management System",
    font=("Arial", 18)
)
label.pack(pady=50)

root.mainloop()