import tkinter as tk
import customtkinter as ctk
from Middleware.users import User
from Backend.usersRepository import UserRepository
from tkinter import messagebox
from Frontend.admin import Admin

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class Login:
    def __init__(self, root, register_window_callback, exit_application):
        self.root = root
        self.exit_application = exit_application

        label = ctk.CTkLabel(root,
                             text='Login Form', font=('Helvetica', 20, 'bold'), width=250)
        label.grid(row=0, columnspan=2, pady=30, sticky='ew', padx=20)

        # Add widgets and functionality to the new window as needed

        # username Label
        username_label = ctk.CTkLabel(root,
                                      text="Username")
        username_label.grid(row=1, column=0,
                            padx=10, pady=10,
                            sticky="ew")

        # username Entry Field
        self.username_entry = ctk.CTkEntry(root,
                                           placeholder_text="Username", width=150)
        self.username_entry.grid(row=1, column=1,
                                 columnspan=2, padx=10,
                                 pady=10, sticky="ew")

        # password Label
        password_label = ctk.CTkLabel(root,
                                      text="Password")
        password_label.grid(row=2, column=0,
                            padx=10, pady=10,
                            sticky="ew")

        # password Entry Field
        self.password_entry = ctk.CTkEntry(root,
                                           placeholder_text="Password", width=150, show='*')
        self.password_entry.grid(row=2, column=1,
                                 columnspan=2, padx=10,
                                 pady=10, sticky="ew")

        # Login Button
        self.login_btn = ctk.CTkButton(root,
                                       text="Login", command=self.UserLogin)
        self.login_btn.grid(row=3, column=1,
                            columnspan=2,
                            padx=10, pady=10,
                            sticky="ew")

        # Register Button
        self.register_btn = ctk.CTkButton(root,
                                          text="Register Here !!!", fg_color='white', text_color='black', command=self.reopen_register_window)
        self.register_btn.grid(row=4, column=1,
                               columnspan=2,
                               padx=10, pady=50,
                               sticky="ew")

        # Callback function to reopen the login window
        self.register_window_callback = register_window_callback

    def UserLogin(self):
        user = User(username=self.username_entry.get(),
                    password=self.password_entry.get())
        result = UserRepository.Login(user)

        if result != None:
            # messagebox.showinfo(
            #     "Success", "Welcome Mr. {}.".format(self.username_entry.get()))
            self.open_admin_window(user.getName())
        else:
            messagebox.showerror("Error", "Something went wrong with database")

    # Back to Register window

    def reopen_register_window(self):
        self.root.withdraw()  # Hide the current (login) window
        # Call the callback function to reopen the register window
        self.register_window_callback()

    def open_admin_window(self, name):
        self.admin_window = ctk.CTkToplevel(self.root)
        self.admin_window.title("Dashboard")
        self.admin_window.geometry('1000x650')
        # self.admin_window.resizable(False, False)

        # Create an instance of the loginwindow class from login.py
        self.admin_window_content = Admin(
            self.admin_window, self, name)
        # call back function to close the window
        self.admin_window.protocol("WM_DELETE_WINDOW", self.close_application)

        self.root.withdraw()  # Hide the register window

    def close_application(self):
        self.root.destroy()
        self.exit_application.Exit()
