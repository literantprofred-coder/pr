import tkinter as tk
from tkinter import messagebox

root = tk.Tk()

def show_msg():
    messagebox.showinfo("Message","Hello, Python")

tk.Button(root,
          text = "Show Message",
          command=show_msg).pack()

root.mainloop()
