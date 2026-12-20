import webbrowser
from tkinter import *

# initialize tkinter ==========================================================
root = Tk()
root.title("Python Calculator")
root.geometry("200x285")

# variables ===================================================================
layout = [
    ["1", "2", "3", "/"],
    ["4", "5", "6", "*"],
    ["7", "8", "9", "-"],
    ["0", "⬅️", "=", "+"],
]

# widgets ======================================================================
expression_title = Label(root, text="Enter your expression:")
expression_title.pack(side="top", anchor="nw", padx=5, pady=5)

expression_entry = Entry(
    root,
)
expression_entry.pack(fill="x", padx=5)

buttons_frame = Frame(root)
buttons_frame.pack(pady=10)

aminsources_label = Label(root, text="AminSources.")
aminsources_label.pack(side="left")

github_btn = Button(root, text="GitHub", command=lambda: open_github())
github_btn.pack(side="left")


# functions =====================================================================
# ? handles every button click: evaluate "=", backspace "⬅️", or append text.
def on_click(text):
    if text == "=":
        try:
            result = eval(expression_entry.get())
            expression_entry.delete(0, END)
            expression_entry.insert(0, str(result))
        except (ZeroDivisionError, SyntaxError, NameError, TypeError):
            expression_entry.delete(0, END)
            expression_entry.insert(0, "ERROR")
    elif text == "⬅️":
        current = expression_entry.get()
        expression_entry.delete(0, END)
        expression_entry.insert(0, current[:-1])
    else:
        expression_entry.insert(END, text)


# ? build the entire button grid from 'layout'
for r, row in enumerate(layout):
    for c, text in enumerate(row):
        btn = Button(
            buttons_frame,
            text=text,
            width=5,
            height=2,
            command=lambda t=text: on_click(t),
        )
        btn.grid(row=r, column=c, padx=2, pady=2)


# ? open the developer github page in the default browser
def open_github():
    webbrowser.open("https://github.com/aminsources")


# start the GUI event loop
root.mainloop()
