import customtkinter as ctk
import tkinter
from CTkTable import *

from Backend.usersRepository import UserRepository


ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")


class Admin:
    def __init__(self, root, callback_login_window, name):
        self.root = root
        self.name = name
        self.callback_login_window = callback_login_window

        # configure grid layout (4x4)
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_columnconfigure((2, 3), weight=0)
        self.root.grid_rowconfigure((0, 1, 2), weight=1)

        # create sidebar frame with widgets
        self.sidebar_frame = ctk.CTkFrame(
            root, width=140, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, rowspan=4, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(4, weight=1)

        self.logo_label = ctk.CTkLabel(
            self.sidebar_frame, text="Admin Panel", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.sidebar_button_1 = ctk.CTkButton(
            self.sidebar_frame, command=self.sidebar_button_event)
        self.sidebar_button_1.grid(row=1, column=0, padx=20, pady=10)

        self.sidebar_button_2 = ctk.CTkButton(
            self.sidebar_frame, command=self.sidebar_button_event)
        self.sidebar_button_2.grid(row=2, column=0, padx=20, pady=10)

        self.sidebar_button_3 = ctk.CTkButton(
            self.sidebar_frame, command=self.sidebar_button_event)
        self.sidebar_button_3.grid(row=3, column=0, padx=20, pady=10)

        self.scaling_label = ctk.CTkLabel(
            self.sidebar_frame, text="UI Scaling:", anchor="w")
        self.scaling_label.grid(row=7, column=0, padx=20, pady=(10, 0))
        self.scaling_optionemenu = ctk.CTkOptionMenu(self.sidebar_frame, values=["80%", "90%", "100%", "110%", "120%"],
                                                     command=self.change_scaling_event)
        self.scaling_optionemenu.grid(row=8, column=0, padx=20, pady=(10, 20))

        # creating table
        self.table_label = ctk.CTkLabel(master=root, text='Users List', font=(
            'helvetica', 20, 'bold'), anchor='center')
        self.table_label.grid(
            row=0, column=1, columnspan=2, rowspan=2, sticky="n")
        self.table_value = [['Name', 'Username', 'Address', 'Age', 'Gender']]
        self.user_table = CTkTable(
            master=root, row=1, column=5, values=self.table_value, header_color='#5B0888', text_color='white',
            corner_radius=5, colors=["#713ABE", "#9D76C1"], color_phase="horizontal"
        )
        self.user_table.grid(row=0, column=1, pady=30,
                             padx=10, columnspan=2, rowspan=2, sticky="n")

        # function call to load users
        self.load_users()

        # create switchbutton frame
        self.switch_button_frame = ctk.CTkFrame(root)
        self.switch_button_frame.grid(row=0, column=3, padx=(
            20, 20), pady=(20, 0), sticky="nsew")
        self.switch_var = tkinter.IntVar(value=0)
        self.switch_button_label = ctk.CTkLabel(
            master=self.switch_button_frame, text="Themes", font=('helvetica', 20, 'bold'))
        self.switch_button_label.grid(
            row=0, column=2, pady=10, padx=20, sticky="n")
        self.switch_button = ctk.CTkSwitch(master=self.switch_button_frame, text='Dark Mode', variable=self.switch_var,
                                           command=lambda: self.change_appearance_mode(self.switch_var.get()))
        self.switch_button.grid(row=1, column=2, pady=10, padx=20, sticky="n")

        # Closing the window

        self.root.protocol("WM_DELETE_WINDOW", self.close_window)

    def change_appearance_mode(self, new_state: int):
        old_state = 0
        if (new_state == old_state):
            ctk.set_appearance_mode("Light")
            old_state = 1
        else:
            ctk.set_appearance_mode("Dark")

# load the list of users from the database
    def load_users(self):
        users = UserRepository.GetUsers()

        if (users != None):
            for user in users:
                ID, Name, Username, Address, Age, Gender, Type, Pass = user
                self.user_table.add_row(
                    [Name, Username, Address, Age, Gender])

    def change_scaling_event(self, new_scaling: str):
        new_scaling_float = int(new_scaling.replace("%", "")) / 100
        ctk.set_widget_scaling(new_scaling_float)

    def sidebar_button_event(self):
        print("sidebar_button click")

    # call back function to close the window
    def close_window(self):
        self.root.destroy()
        self.callback_login_window.close_application()


# if __name__ == "__main__":
#     root = ctk.CTk()
#     Admin(root, 'Faisal')
#     root.mainloop()
