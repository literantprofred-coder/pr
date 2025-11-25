import tkinter as tk

In = tk.Tk()

gender = tk.StringVar()

tk.Radiobutton(In,
               text="Male",
               value="Male",
               variable=gender).pack()
tk.Radiobutton(In,
               text="Female",
               value="Female",
               variable=gender).pack()
tk.Radiobutton(In,
               text="Transgender",
               value="Transgender",
               variable=gender).pack()
tk.Radiobutton(In,
               text="Neuter",
               value="Neuter",
               variable=gender).pack()
In.mainloop()
