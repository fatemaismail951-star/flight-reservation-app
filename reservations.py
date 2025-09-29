import tkinter as tk
from tkinter import ttk
from edit_reservation import edit_page
from database import connect_db

def reservations_page(root, show_home):
    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(root, text="All Reservations").pack(pady=10)

    tree = ttk.Treeview(root, columns=("ID","Name","Flight","Departure","Destination","Date","Seat"), show="headings")
    for col in ("ID","Name","Flight","Departure","Destination","Date","Seat"):
        tree.heading(col, text=col)
    tree.pack()

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM reservations")
    rows = cursor.fetchall()
    for row in rows:
        tree.insert("", tk.END, values=row)
    conn.close()

    def delete():
        selected = tree.selection()
        if selected:
            item = tree.item(selected[0])["values"][0]
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM reservations WHERE id=?", (item,))
            conn.commit()
            conn.close()
            reservations_page(root, show_home)

    def edit():
        selected = tree.selection()
        if selected:
            item = tree.item(selected[0])["values"][0]
            edit_page(root, show_home, item)

    tk.Button(root, text="Delete", command=delete).pack(pady=5)
    tk.Button(root, text="Edit", command=edit).pack(pady=5)
    tk.Button(root, text="Back", command=show_home).pack(pady=5)
