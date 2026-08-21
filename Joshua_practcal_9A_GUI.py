import tkinter as tk
from tkinter import messagebox

def linear_probing_insert(hash_size, data):
    hash_table = [None] * hash_size
    for value in data:
        hash_index = value % hash_size
        original_index = hash_index
        while hash_table[hash_index] is not None:
            hash_index = (hash_index + 1) % hash_size
            if hash_index == original_index:
                messagebox.showwarning("Table Full", f"Couldn't insert {value}. Hash table is full!")
                return hash_table
        hash_table[hash_index] = value
    return hash_table

def update_value(hash_table, old_value, new_value):
    hash_size = len(hash_table)
    hash_index = old_value % hash_size
    original_index = hash_index
    while hash_table[hash_index] is not None:
        if hash_table[hash_index] == old_value:
            hash_table[hash_index] = new_value
            messagebox.showinfo("Success", f"Updated {old_value} to {new_value} at index {hash_index}.")
            return hash_table
        hash_index = (hash_index + 1) % hash_size
        if hash_index == original_index:
            break
    messagebox.showerror("Not Found", f"Value {old_value} not found in the hash table.")
    return hash_table

class HashTableGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Linear Probing Hash Table")
        self.root.geometry("550x400")
        self.hash_table = []

        insert_frame = tk.LabelFrame(root, text=" 1. Insert Data ", padx=10, pady=10)
        insert_frame.pack(fill="x", padx=15, pady=5)

        tk.Label(insert_frame, text="Hash Size:").grid(row=0, column=0, sticky="w")
        self.size_entry = tk.Entry(insert_frame, width=8)
        self.size_entry.grid(row=0, column=1, padx=5, sticky="w")
        self.size_entry.insert(0, "5")

        tk.Label(insert_frame, text="Data (spaces):").grid(row=0, column=2, padx=5, sticky="w")
        self.data_entry = tk.Entry(insert_frame, width=18)
        self.data_entry.grid(row=0, column=3, padx=5, sticky="w")
        self.data_entry.insert(0, "10 15 20")

        tk.Button(insert_frame, text="Insert", command=self.handle_insert, bg="#4CAF50", fg="white").grid(row=0, column=4, padx=5)

        update_frame = tk.LabelFrame(root, text=" 2. Update Value ", padx=10, pady=10)
        update_frame.pack(fill="x", padx=15, pady=5)

        tk.Label(update_frame, text="Old Value:").grid(row=0, column=0, sticky="w")
        self.old_val_entry = tk.Entry(update_frame, width=8)
        self.old_val_entry.grid(row=0, column=1, padx=5, sticky="w")

        tk.Label(update_frame, text="New Value:").grid(row=0, column=2, padx=5, sticky="w")
        self.new_val_entry = tk.Entry(update_frame, width=8)
        self.new_val_entry.grid(row=0, column=3, padx=5, sticky="w")

        tk.Button(update_frame, text="Update", command=self.handle_update, bg="#2196F3", fg="white").grid(row=0, column=4, padx=5)

        self.table_frame = tk.Frame(root, pady=20)
        self.table_frame.pack()

    def render_table(self):
        for widget in self.table_frame.winfo_children():
            widget.destroy()

        for i, val in enumerate(self.hash_table):
            slot_frame = tk.Frame(self.table_frame, padx=5)
            slot_frame.pack(side=tk.LEFT)

            tk.Label(slot_frame, text=f"Index {i}", font=("Arial", 9, "bold")).pack()

            display_val = str(val) if val is not None else "None"
            bg_color = "#e0f7fa" if val is not None else "#ffffff"

            box = tk.Label(
                slot_frame,
                text=display_val,
                width=6,
                height=2,
                relief="solid",
                borderwidth=1,
                bg=bg_color,
                font=("Arial", 11)
            )
            box.pack(pady=5)

    def handle_insert(self):
        try:
            hash_size = int(self.size_entry.get())
            data_input = self.data_entry.get()
            data = list(map(int, data_input.split())) if data_input.strip() else []

            self.hash_table = linear_probing_insert(hash_size, data)
            self.render_table()
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric inputs.")

    def handle_update(self):
        if not self.hash_table:
            messagebox.showwarning("Warning", "Hash table is empty. Insert data first!")
            return

        try:
            old_val = int(self.old_val_entry.get())
            new_val = int(self.new_val_entry.get())

            self.hash_table = update_value(self.hash_table, old_val, new_val)
            self.render_table()
        except ValueError:
            messagebox.showerror("Error", "Please enter valid integers for updates.")

if __name__ == "__main__":
    root = tk.Tk()
    app = HashTableGUI(root)
    root.mainloop()
