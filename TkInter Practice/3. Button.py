import tkinter as tk

root = tk.Tk()

def clk():
    print("Button Clicked, Fire !")

btn = tk.Button(root,
                text = "Click Here",
                command=clk)
btn.pack()

root.mainloop()
