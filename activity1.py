from tkinter import *
root = Tk()
root.geometry("300x300")
root.title("main")
def proper():
    top = Toplevel()
    top.geometry("200x100")
    top.title("tippitytop")
    label = Label(top, text = "This is the top part")
    label.pack()
    top.mainloop()
r = Button(root, text = "PUSH ME!!!" , command =  proper)
r.pack()
root.mainloop()
