class Welcome():
    def A (self):
        from tkinter import Tk, Button, Label
        from PIL import Image, ImageTk

        root = Tk()
        root.geometry('600x400')
        root.title('Welcome Screen')

        def student():
            root.destroy()
            from Students_design import students_logIn
            students_logIn.User().pro()

        def instructor():
            root.destroy()
            from instractor_design import instractor_logIn
            instractor_logIn.T().p()

        bg_image_path = r"C:\Users\mostafa\Pictures\Screenshots\Screenshot 2024-07-18 233926.png"
        background_image = Image.open(bg_image_path)
        self.background_photo = ImageTk.PhotoImage(background_image)

        background_label = Label(root, image=self.background_photo)
        background_label.place(x=0, y=0, relwidth=1, relheight=1)

        welcome_label = Label(root, text="Welcome to the System", font=("Arial", 20), fg="white", bg="red")
        welcome_label.place(x=150, y=50)

        student_button = Button(root, text="Student", font=("Arial", 14), command=student)
        student_button.place(x=200, y=250)

        instructor_button = Button(root, text="Instructor", font=("Arial", 14), command=instructor)
        instructor_button.place(x=300, y=250)

        root.mainloop()

Welcome().A()

