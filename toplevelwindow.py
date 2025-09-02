from tkinter import *

root = Tk()
root.geometry("400x300")
root.title("main")

# Function to open NEw(top Level) wndow
def topwin():
    #Setting up top window
    top = Toplevel()
    top.geometry("180x100")
    top.title("toplevel")
    l2= Label(top, text= "This is toplevel window")
    l2.pack()

    top.mainloop()

# Adding a label and button to root
l = Label(root, text = "This is root window")
btn = Button(root, text = "Click here to open another window", command = topwin)

l.pack()
btn.pack()