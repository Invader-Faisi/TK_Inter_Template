from Frontend.login import Login
from Middleware.users import User
from tkinter import messagebox
from Backend.usersRepository import UserRepository

import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class Registration:
    def __init__(self, root):
        self.root = root
        self.root.title("Registration")
        self.root.geometry('350x600')
        self.root.resizable(False, False)

        label = ctk.CTkLabel(root,
                             text='Registration Form', font=('Helvetica', 26, 'bold'), width=250)
        label.grid(row=0, columnspan=2, pady=30, sticky='ew', padx=50)

        # Name Label
        name_label = ctk.CTkLabel(root,
                                  text="Name")
        name_label.grid(row=1, column=0,
                        padx=20, pady=10,
                        sticky="ew")

        # Name Entry Field
        self.name_entry = ctk.CTkEntry(root,
                                       placeholder_text="Name", width=200)
        self.name_entry.grid(row=1, column=1,
                             columnspan=3, padx=30,
                             pady=10, sticky="ew")

        # username Label
        username_label = ctk.CTkLabel(root,
                                      text="Username")
        username_label.grid(row=2, column=0,
                            padx=20, pady=10,
                            sticky="ew")

        # username Entry Field
        self.username_entry = ctk.CTkEntry(root,
                                           placeholder_text="Username", width=200)
        self.username_entry.grid(row=2, column=1,
                                 columnspan=3, padx=30,
                                 pady=10, sticky="ew")

        # address Label
        address_label = ctk.CTkLabel(root,
                                     text="Address")
        address_label.grid(row=3, column=0,
                           padx=20, pady=10,
                           sticky="ew")

        # address Entry Field
        self.address_entry = ctk.CTkEntry(root,
                                          placeholder_text="Address", width=200)
        self.address_entry.grid(row=3, column=1,
                                columnspan=3, padx=30,
                                pady=10, sticky="ew")

        # Age Label
        age_label = ctk.CTkLabel(root,
                                 text="Age")
        age_label.grid(row=4, column=0,
                       padx=30, pady=10,
                       sticky="ew")

        # Age Entry Field
        self.age_entry = ctk.CTkEntry(root,
                                      placeholder_text="18", width=200)
        self.age_entry.grid(row=4, column=1,
                            columnspan=3, padx=30,
                            pady=10, sticky="ew")

        # Gender Label
        gender_label = ctk.CTkLabel(root,
                                    text="Gender")
        gender_label.grid(row=5, column=0,
                          padx=30, pady=10,
                          sticky="ew")

        # Gender Entry Field
        self.gender_option = ctk.CTkOptionMenu(root,
                                               values=["Male",
                                                       "Female"])
        self.gender_option.grid(row=5, column=1,
                                padx=30, pady=10,
                                columnspan=2, sticky="ew")

        # type Label
        type_label = ctk.CTkLabel(root,
                                  text="User")
        type_label.grid(row=6, column=0,
                        padx=30, pady=10,
                        sticky="ew")

        # type Entry Field
        self.type_option = ctk.CTkOptionMenu(root,
                                             values=["Admin",
                                                     "Driver"])
        self.type_option.grid(row=6, column=1,
                              padx=30, pady=10,
                              columnspan=2, sticky="ew")

        # password Label
        password_label = ctk.CTkLabel(root,
                                      text="Password")
        password_label.grid(row=7, column=0,
                            padx=20, pady=10,
                            sticky="ew")

        # password Entry Field
        self.password_entry = ctk.CTkEntry(root,
                                           placeholder_text="Password", width=200, show='*')
        self.password_entry.grid(row=7, column=1,
                                 columnspan=3, padx=30,
                                 pady=10, sticky="ew")

        # Register Button
        self.register_btn = ctk.CTkButton(root,
                                          text="Register", command=self.Register)
        self.register_btn.grid(row=8, column=1,
                               columnspan=2,
                               padx=30, pady=10,
                               sticky="ew")

        # login Button
        self.login_btn = ctk.CTkButton(root,
                                       text="Login Here !!!", fg_color='white', text_color='black', command=self.open_login_window)
        self.login_btn.grid(row=9, column=1,
                            columnspan=2,
                            padx=30, pady=50,
                            sticky="ew")

    def Register(self):
        user = User(name=self.name_entry.get(), username=self.username_entry.get(), address=self.address_entry.get(
        ), age=self.age_entry.get(), gender=self.gender_option.get(), type=self.type_option.get(), password=self.password_entry.get())
        result = UserRepository.Register(user)

        if result:
            messagebox.showinfo(
                "Success", "Your Username is {}. Login with it.".format(self.username_entry.get()))
            self.open_login_window()
        else:
            messagebox.showerror("Error", "Something went wrong with database")

    def open_login_window(self):
        self.login_window = ctk.CTkToplevel(self.root)
        self.login_window.title("Login")
        self.login_window.geometry('300x400')
        self.login_window.resizable(False, False)

        # Create an instance of the loginwindow class from login.py
        self.login_window_content = Login(
            self.login_window, self.reopen_register_window, self)
        # call back function to destroy the window
        self.login_window.protocol("WM_DELETE_WINDOW", self.Exit)
        self.root.withdraw()  # Hide the register window

    def reopen_register_window(self):
        self.root.deiconify()  # Show the register window again

    def Exit(self):
        self.root.destroy()


class App:
    def __init__(self, root):
        self.root = root
        self.register_window = Registration(root)


if __name__ == "__main__":
    root = ctk.CTk()
    app = App(root)
    root.mainloop()
