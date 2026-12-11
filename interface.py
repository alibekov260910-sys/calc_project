import tkinter as tk

def on_click():
    pass

root = tk.Tk()
root.title("Калькулятор")

display = tk.Label(root, text="0", font=("Arial", 20), height=2)
display.pack(fill="x")

rows = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", "=", "+"]
]

for row_items in rows:
    frame = tk.Frame(root)
    frame.pack()
    for text in row_items:
        tk.Button(frame, text=text, font=("Arial", 16), width=5, height=2, command=on_click).pack(side="left")

root.mainloop()
