class T ():
  def p(self ):
        from tkinter import Tk, Button, Entry, Label, StringVar, messagebox
        from PIL import Image, ImageTk
        from database import database_sqlite_instractors

        root = Tk()
        root.geometry('600x400')
        root.title('Login Page')

        v1 = StringVar()
        v2 = StringVar()
        v3 = StringVar()

        def log():
            nums = database_sqlite_instractors.Db().chek_user(v1.get(), v2.get(),v3.get())
            if nums == 3:
                messagebox.showinfo("Login", "You have successfully logged in")
                root.destroy()
                from Students_design import UserScreen
                UserScreen.C().I()
            elif nums == 2:
                messagebox.showinfo("Login", "ID is wrong")
            elif nums == 1:
                messagebox.showinfo("Login", "Password is wrong")
            else:
                messagebox.showinfo("Login", "Invalid data")

        def sign():
            root.destroy()
            from instractor_design import instractor_signUp
            instractor_signUp.S().frame()

        background_image = Image.open(r"C:\Users\mostafa\Pictures\Screenshots\Screenshot 2024-07-18 233926.png")
        background_photo = ImageTk.PhotoImage(background_image)

        background_label = Label(root, image=background_photo)
        background_label.place(x=0, y=0, relwidth=1, relheight=1)

        welcome_label = Label(root, text="Welcome, please enter username , password and id", font=("Arial", 16), fg="red", bg="white")
        welcome_label.place(x=80, y=20)

        username_label = Label(root, text="User Name", font=("Arial", 14), bg="white")
        username_label.place(x=150, y=150)
        username_entry = Entry(root, textvariable=v1, font=("Arial", 14))
        username_entry.place(x=300, y=150)

        password_label = Label(root, text="Password", font=("Arial", 14), bg="white")
        password_label.place(x=150, y=200)
        password_entry = Entry(root, textvariable=v2, font=("Arial", 14), show="*")
        password_entry.place(x=300, y=200)

        id_label = Label(root, text="ID", font=("Arial", 14), bg="white")
        id_label.place(x=150, y=250)
        id_entry = Entry(root, textvariable=v3, font=("Arial", 14), show="*")
        id_entry.place(x=300, y=250)

        signin_button = Button(root, text="Sign In", font=("Arial", 12), command=log)
        signin_button.place(x=300, y=300)

        signup_button = Button(root, text="Sign Up", font=("Arial", 12), command=sign)
        signup_button.place(x=400, y=300)

        root.mainloop()
