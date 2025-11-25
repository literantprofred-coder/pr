import tkinter as tk

In = tk.Tk()

lst = tk.Listbox(In)
lst.insert(1, "Python")
lst.insert(2, "C++")
lst.insert(3, "C")
lst.insert(4, "JS")

lst.pack(pady = 40, padx = 40)
In.mainloop()
