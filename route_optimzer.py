from tkinter import *
from database import Map
import tkinter
from tkinter import ttk
from functionality import Functionality

maps = Map('map.txt')
city_map = maps.create_map()

functionality = Functionality()

class GraphicalMap ():
    def __init__ (self, canvas):
        self.map = functionality.traffic()
        self.rows = len(self.map)
        self.columns = len(self.map[0]) 
        self.pixel_size = 20
        self.canvas = canvas

        self.draw_map()

    def draw_map (self):
        for row in range(self.rows):
            for column in range (self.columns):
                x1 = column * self.pixel_size
                y1 = row * self.pixel_size
                x2 = x1 + self.pixel_size
                y2 = y1 + self.pixel_size

                if (self.map[row][column] == ' '):
                    colour = "black"
                elif (self.map[row][column] == None):
                    colour = "red"
                else: 
                    colour = 'green'

                self.canvas.create_rectangle(x1, y1, x2, y2, fill=colour, outline="white")

    def draw_directions (self, start, directions):
        x, y = start
        for direction in directions:
            if direction == 'Right':
                x += 1
            elif direction == 'left':
                x -= 1
            elif direction == 'up':
                y += 1
            elif direction =='down':
                y -= 1

            x1 = x * self.pixel_size
            y1 = y * self.pixel_size
            x2 = x1 * self.pixel_size
            y2 = y1 * self.pixel_size

            self.canvas.create_rectangle(x1, y1, x2, y2, fill="blue", outline="white")

class AccountManager():

    def __init__(self):
        self.accounts_file = "accounts_registered.txt"

    def account_search(self, gmail, password):
        with open(self.accounts_file, "r") as input_file:
            for line in input_file:
                account_info = line.strip().split()
                if account_info[0] == gmail and account_info[1] == password:
                    return True
        return False

    def account_create(self, gmail, password):
        with open(self.accounts_file, "a") as output_file:
            account = f"{gmail} {password}"
            output_file.write(f"{account}\n")

def search(event):
    global place
    place = event.widget.get()
    if place == "":
        search_bar["values"] = locations
    else:
        data = []
        for i in locations:
            if place.lower() in i.lower():
                data.append(i)
        search_bar["values"] = data

def route_panel():
    global search_bar, locations
    for widget in window.winfo_children():
        widget.destroy()

    pixel_size = 20
    columns = len(maps.create_map())
    rows = len(maps.create_map()[0])

    canvas = tkinter.Canvas(window, width=columns * pixel_size, height=rows * pixel_size)
    canvas.pack(side='top')

    graphical_map = GraphicalMap(canvas)

    locations = []
    locations.extend(maps.landmarks().keys())

    search_bar = ttk.Combobox(window, value=locations, font=('Helvetica bold', 22), width=25, height=2)
    search_bar.set("Search")
    search_bar.place(x=150, y=10)
    search_bar.bind("<KeyRelease>", search) 

    start = functionality.get_location()
    landmarks = maps.landmarks()
    point = landmarks[place]
    directions = functionality.get_directions(start, point)
    graphical_map.draw_directions(directions)

def register_process():
    gmail = gmail_entry.get()
    password = password_entry.get()
    account_manager.account_create(gmail, password)
    homepage_back()

def login_proccess():
    gmail = gmail_entry.get()
    password = password_entry.get()
    if (account_manager.account_search(gmail, password) == True):
        route_panel()

    elif (account_manager.account_search(gmail, password) == False):
        invalid_label = tkinter.Label(window, text=("Incorrect password "
                                                    "or gmail"),
                                      fg=(medium_turquoise),
                                      bg=(steel_teal),
                                      font=('Helvetica bold', 18))
        invalid_label.place(x=220, y=320)

# Function to go back to homepage
def homepage_back():
    global music_icon, music_icon_img

    for widget in window.winfo_children():
        widget.destroy()

    login_button = tkinter.Button(window, text= ("Login"), bg=(warm_black),
                                  fg= (mountain_meadow), font=('Helvetica bold', 22),
                                  width=10, height=2, command=login)
    login_button.place(x = 130, y = 280)

    register_button = tkinter.Button(window, text= ("Register"), bg= (warm_black),
                                     fg= (mountain_meadow), font=('Helvetica bold', 22),
                                  width=10, height=2, command=register)
    register_button.place(x = 480, y = 280)

    program_title = tkinter.Label(window, text=("Route Optimizer"),
                                  fg= (medium_turquoise), bg=(steel_teal),
                                  font=('Helvetica bold', 30), width=20,
                                  height=5)
    program_title.place(x = 165, y = 35)

# Function for register page
def register():
    global gmail_entry, password_entry

    for widget in window.winfo_children():
        widget.destroy()

    # Code for gmail and password entry boxes
    gmail_label = tkinter.Label(window, text="Gmail:", bg=steel_teal,
                                fg=medium_turquoise
                                , font=('Helvetica bold', 20))
    gmail_label.place(x = 110, y = 220)

    gmail_entry = tkinter.Entry(window, bg=warm_black, fg=mountain_meadow,
                                font=('Helvetica bold', 18))
    gmail_entry.place(x = 110, y = 260)

    password_label = tkinter.Label(window, text="Password:", bg=steel_teal,
                                   fg=medium_turquoise
                                   , font=('Helvetica bold', 20))
    password_label.place(x = 410, y = 220)

    password_entry = tkinter.Entry(window, bg=warm_black, fg=mountain_meadow,
                                   font=('Helvetica bold', 18))
    password_entry.place(x = 410, y = 260)

    # Code for enter and back button
    enter_button = tkinter.Button(window, text="Register", bg=warm_black,
                                  fg=mountain_meadow,
                                  font=('Helvetica bold', 22)
                                  , command=register_process)
    enter_button.place(x = 250, y = 400)

    back_button = tkinter.Button(window, text="Back", bg="light blue",
                                 fg=prussian_blue, font=('Helvetica bold', 22)
                                 , command=homepage_back)
    back_button.place(x = 450, y = 400)

# Function for login page
def login():
    global gmail_entry, password_entry

    for widget in window.winfo_children():
        widget.destroy()

    # Code for gmail and password entry boxes
    gmail_label = tkinter.Label(window, text="Gmail:", bg=steel_teal,
                                fg=medium_turquoise
                                , font=('Helvetica bold', 20))
    gmail_label.place(x = 110, y = 220)

    gmail_entry = tkinter.Entry(window, bg=warm_black, fg=mountain_meadow,
                                font=('Helvetica bold', 18))
    gmail_entry.place(x = 110, y = 260)

    password_label = tkinter.Label(window, text="Password:", bg=steel_teal,
                                   fg=medium_turquoise
                                   , font=('Helvetica bold', 20))
    password_label.place(x = 410, y = 220)

    password_entry = tkinter.Entry(window, bg=warm_black, fg=mountain_meadow,
                                   font=('Helvetica bold', 18))
    password_entry.place(x = 410, y = 260)

    # Code for enter and back button
    enter_button = tkinter.Button(window, text="Login", bg=warm_black,
                                  fg=mountain_meadow,
                                  font=('Helvetica bold', 22)
                                  , command= login_proccess)
    enter_button.place(x = 250, y = 400)

    back_button = tkinter.Button(window, text="Back", bg="light blue",
                                 fg=prussian_blue, font=('Helvetica bold', 22)
                                 , command=homepage_back)
    back_button.place(x = 450, y = 400)

# Code for homepage
def main():
    global window, bg, medium_turquoise, steel_teal, warm_black
    global prussian_blue,  mountain_meadow
    global account_manager

    window = tkinter.Tk()
    window.geometry("800x700")
    window.title("Route Optimizer")

    medium_turquoise = "#172A3A"
    steel_teal = "#508991"
    mountain_meadow = "#09BC8A"
    warm_black = "#004346"
    prussian_blue = "#172A3A"

    window.configure(bg=steel_teal)

    # Code for the login and register button
    login_button = tkinter.Button(window, text= ("Login"), bg=(warm_black),
                                  fg= (mountain_meadow), font=('Helvetica bold', 22),
                                  width=10, height=2, command=login)
    login_button.place(x = 130, y = 280)

    register_button = tkinter.Button(window, text= ("Register"), bg= (warm_black),
                                     fg= (mountain_meadow), font=('Helvetica bold', 22),
                                  width=10, height=2, command=register)
    register_button.place(x = 480, y = 280)

    program_title = tkinter.Label(window, text=("Route Optimizer"),
                                  fg= (medium_turquoise), bg=(steel_teal),
                                  font=('Helvetica bold', 30), width=20,
                                  height=5)
    program_title.place(x = 165, y = 35)

    account_manager = AccountManager()

    window.mainloop()

main()