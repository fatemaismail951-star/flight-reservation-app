import tkinter as tk
from tkinter import messagebox
from database import connect_db

def booking_page(root, show_home):
    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(root, text="Book Flight").pack(pady=10)
    name = tk.Entry(root)
    flight_number = tk.Entry(root)
    departure = tk.Entry(root)
    destination = tk.Entry(root)
    date = tk.Entry(root)
    seat_number = tk.Entry(root)

    tk.Label(root, text="Name").pack()
    name.pack()
    tk.Label(root, text="Flight Number").pack()
    flight_number.pack()
    tk.Label(root, text="Departure").pack()
    departure.pack()
    tk.Label(root, text="Destination").pack()
    destination.pack()
    tk.Label(root, text="Date").pack()
    date.pack()
    tk.Label(root, text="Seat Number").pack()
    seat_number.pack()

    def submit():
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number) VALUES (?, ?, ?, ?, ?, ?)",
                       (name.get(), flight_number.get(), departure.get(), destination.get(), date.get(), seat_number.get()))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Reservation added")
        show_home()

    tk.Button(root, text="Submit", command=submit).pack(pady=10)
    tk.Button(root, text="Back", command=show_home).pack()
