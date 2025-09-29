import tkinter as tk
from home import home_page
from database import init_db

if __name__ == "__main__":
    init_db()
    root = tk.Tk()
    root.title("Flight Reservation App")
    root.geometry("500x500")
    home_page(root)
    root.mainloop()
