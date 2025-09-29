import tkinter as tk
from booking import booking_page
from reservations import reservations_page

def home_page(root):
    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(root, text="Flight Reservation System").pack(pady=20)
    tk.Button(root, text="Book Flight", command=lambda: booking_page(root, lambda: home_page(root))).pack(pady=10)
    tk.Button(root, text="View Reservations", command=lambda: reservations_page(root, lambda: home_page(root))).pack(pady=10)
