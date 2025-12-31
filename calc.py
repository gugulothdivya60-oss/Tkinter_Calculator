import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.configure(bg="black")
root.resizable(True, False)

# Entry box
entry = tk.Entry(
    root,
    font=("Segoe UI", 20),
    bg="black",
    fg="white",
    bd=0,
    justify="right"
)
entry.grid(row=0, column=0, columnspan=4, padx=12, pady=12, ipadx=10, ipady=10)

# Functions
def press(v):
    entry.insert(tk.END, v)

def clear():
    entry.delete(0, tk.END)

def cal():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Buttons
buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+"
]

row = 1
col = 0

for b in buttons:
    if b == "=":
        cmd = cal
    else:
        cmd = lambda x=b: press(x)

    btn = tk.Button(
        root,
        text=b,
        command=cmd,
        font=("Segoe UI", 16),
        width=5,
        height=2,
        bg="orange" if b in "+-*/=" else "darkgray",
        fg="white",
        bd=0
    )

    btn.grid(row=row, column=col, padx=6, pady=6)

    col += 1
    if col == 4:
        col = 0
        row += 1

# Clear button
clear_btn = tk.Button(
    root,
    text="C",
    width=22,
    height=2,
    bg="red",
    fg="white",
    font=("Segoe UI", 16),
    command=clear
)
clear_btn.grid(row=row, column=0, columnspan=4, padx=6, pady=6)

root.mainloop()
