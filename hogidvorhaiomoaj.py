from tkinter import *
from tkinter import messagebox
window = Tk()
window.title ("I don't know what to put here")
window.geometry("100x100")


def handle_keypress(event):
    print (event.char)

window.bind("<Key>", handle_keypress)

def handle_click(event):
    print ("Button has been clicked. Activating intercontinental ballistic missile to exact IP adress. Just kidding.")

def msg():
    messagebox.showinfo("Hello", "You clicked the button! Check the terminal")

button = Button(window, text="Click me", command=msg)
button.pack()

button.bind("<Button-1>", handle_click)
window.mainloop()