class C ():
    def I(self):
        from tkinter import Tk,Canvas
        root = Tk()
        root.geometry('500x500')
        c = Canvas(root,width=500,height=500,bg="blue")
        c.pack()
        c.mainloop()