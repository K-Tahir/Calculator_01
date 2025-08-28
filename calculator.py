# Importing tkinter library
from tkinter import *
# function for accepting text & evaluating 
def click(event):
    global screenvalue, screen
    text = event.widget.cget("text")
    if text == "=":
        if screenvalue.get().isdigit():
            value = int(screenvalue.get())
        else:
            try:
                value  = eval(screenvalue.get())
                screenvalue.set(value)
                screen.update()
            except:
                screenvalue.set("Error")
                screen.update()
    elif text == "C":
        screenvalue.set("")
        screen.update()
    elif text == "X":
        current = screenvalue.get()
        screenvalue.set(current[:-1])
        screen.update()
    else:
        screenvalue.set(screenvalue.get() + text)
        screen.update()
# Defining GUI and customizing GUI 
root = Tk()
root.title("Calculator--By Tahir")
root.geometry("400x600")
# root.iconbitmap("Icon.ico")
root.configure(background="black", cursor="hand2", bd=10, padx=5,pady=5,relief="sunken")

# Defining & accepting Values from Entry field
screenvalue = StringVar()
screenvalue.set("")
screen = Entry(root, textvar=screenvalue, font="lucida 40 bold", relief="sunken", bd=10, borderwidth=5, foreground="black", background="gray")
screen.pack(fill=X, ipady=8, ipadx=8, padx=10, pady=10)
# Defining Frame and Butons 
buttons = [
    ["C", "(", ")", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "X", "="]
]
for rows in buttons:
    f = Frame(root, background="gray", relief="groove",borderwidth=2)
    for items in rows:
        butns = Button(f,text=items ,font="lucida 15 bold", padx=10, pady=10, background="green", relief="sunken",bd=5)
        butns.pack(side=LEFT, padx=5, pady=5)
        butns.bind("<Button-1>", click)
    f.pack(padx=40,pady=5)
# running whole GUI 
root.mainloop()