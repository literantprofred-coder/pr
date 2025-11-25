import tkinter as tk

In = tk.Tk()

var1 = tk.IntVar()
var2 = tk.IntVar()
var3 = tk.IntVar()
var4 = tk.IntVar()

chk = tk.Checkbutton(In,
                     text = "Fine",
                     variable = var1)
chk1 = tk.Checkbutton(In,
                      text = "Ok",
                      variable = var2)
chk2 = tk.Checkbutton(In,
                     text = "Pretty",
                     variable = var3)
chk3 = tk.Checkbutton(In,
                     text = "Bad",
                     variable = var4)
chk.pack()
chk1.pack()
chk2.pack()
chk3.pack()
In.mainloop()
