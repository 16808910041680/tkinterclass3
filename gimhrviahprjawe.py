#inch to cm and cm to inch converter
from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("Inch-Cm Converter")
window.geometry("500x500")

def inches_to_cm(entry):
    inches = float(entry.get())
    cm = inches * 2.54
    messagebox.showinfo("Result", f"{inches} inches is {cm} cm")
def cm_to_inches(entry):
    cm = float(entry.get())
    inches = cm / 2.54
    messagebox.showinfo("Result", f"{cm} cm is {inches} inches")
def clear_entry(entry):
    entry.delete(0, END)
input = Entry(window)
input.pack()
button1 = Button(window, text="Inches to Cm", command=lambda: inches_to_cm(input))
button1.pack()
button2 = Button(window, text="Cm to Inches", command=lambda: cm_to_inches(input))
button2.pack()
button3 = Button(window, text="Clear", command=lambda: clear_entry(input))
button3.pack()
window.mainloop()