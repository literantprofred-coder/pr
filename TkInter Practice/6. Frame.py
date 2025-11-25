import tkinter as tk

root = tk.Tk()

frm = tk.Frame(root,
               borderwidth=2,
               relief="solid")
frm.pack(pady=10)

tk.Label(frm, text = "Inside Frame").pack()

root.mainloop()
