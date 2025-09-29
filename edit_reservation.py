import tkinter as tk
from tkinter import messagebox
from database import connect_db

def edit_page(root, show_home, reservation_id):
    for widget in root.winfo_children():
        widget.destroy()

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM reservations WHERE id=?", (reservation_id,))
    data = cursor.fetchone()
    conn.close()

    tk.Label(root, text="Edit Reservation").pack(pady=10)
    name = tk.Entry(root)
    name.insert(0, data[1])
    flight_number = tk.Entry(root)
    flight_number.insert(0, data[2])
    departure = tk.Entry(root)
    departure.insert(0, data[3])
    destination = tk.Entry(root)
    destination.insert(0, data[4])
    date = tk.Entry(root)
    date.insert(0, data[5])
    seat_number = tk.Entry(root)
    seat_number.insert(0, data[6])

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

    def update():
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("UPDATE reservations SET name=?, flight_number=?, departure=?, destination=?, date=?, seat_number=? WHERE id=?",
                       (name.get(), flight_number.get(), departure.get(), destination.get(), date.get(), seat_number.get(), reservation_id))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Reservation updated")
        show_home()

    tk.Button(root, text="Update", command=update).pack(pady=10)
    tk.Button(root, text="Back", command=show_home).pack()
