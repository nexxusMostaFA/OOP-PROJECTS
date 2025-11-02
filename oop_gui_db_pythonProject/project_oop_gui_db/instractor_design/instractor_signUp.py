
class S ():
    def frame(self):
        from tkinter import Tk, Button, Entry, Label, StringVar,messagebox
        from PIL import Image, ImageTk
        from database import database_sqlite_instractors
        import bcrypt

        root = Tk()
        root.geometry('600x400')
        root.title('Sign Up Page')

        v1 = StringVar()
        v2 = StringVar()
        v3 = StringVar()
        v4 = StringVar()
        v5 = StringVar()

        def hash_password(password):
            hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
            return hashed

        def check_password_matching():
            password = v2.get()
            confirm_password = v5.get()
            if password == confirm_password:
                hashed_password = hash_password(password)
                database = database_sqlite_instractors.Db()
                database.insert(v1.get(), hashed_password, v3.get(), v4.get())
                messagebox.showinfo("Successful sign up", "You have successfully inserted data")
                root.destroy()
            else:
                messagebox.showerror("Error", "Passwords do not match! Please try again.")

        background_image = Image.open(r"C:\Users\mostafa\Pictures\Screenshots\Screenshot 2024-07-18 233926.png")
        background_photo = ImageTk.PhotoImage(background_image)

        background_label = Label(root, image=background_photo)
        background_label.place(x=0, y=0, relwidth=1, relheight=1)

        welcome_label = Label(root, text="PLEASE. FILL ALL INFORMATION", font=("Arial", 16), fg="red", bg="white")
        welcome_label.place(x=150, y=20)

        username_label = Label(root, text="User name", font=("Arial", 14), bg="white")
        username_label.place(x=100, y=100)
        username_entry = Entry(root, textvariable=v1, font=("Arial", 14))
        username_entry.place(x=250, y=100)

        password = Label(root, text="Password", font=("Arial", 14), bg="white")
        password.place(x=100, y=150)
        password_entry = Entry(root, textvariable=v2, font=("Arial", 14))
        password_entry.place(x=250, y=150)

        passwordConf = Label(root, text="Confirm Password", font=("Arial", 14), bg="white")
        passwordConf.place(x=100, y=200)
        password_entry = Entry(root, textvariable=v5, font=("Arial", 14))
        password_entry.place(x=300, y=200)

        id_label = Label(root, text="ID", font=("Arial", 14), bg="white")
        id_label.place(x=100, y=250)
        id_entry = Entry(root, textvariable=v3, font=("Arial", 14), show="*")
        id_entry.place(x=250, y=250)

        course = Label(root, text="Course", font=("Arial", 14), bg="white")
        course.place(x=100, y=300)
        course_entry = Entry(root, textvariable=v4, font=("Arial", 14))
        course_entry.place(x=250, y=300)

        submit_button = Button(root, text="SUBMIT DATA", font=("Arial", 12), bg="red", fg="white", command=check_password_matching)
        submit_button.place(x=300, y=350)

        root.mainloop()
