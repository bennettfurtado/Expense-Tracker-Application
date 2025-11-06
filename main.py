import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Expense Tracker")
root.geometry("500x500")
root.config(bg="white")

expenses = []

def add_expense():
    desc = desc_entry.get()
    category = category_entry.get()
    amount = amount_entry.get()

    if not desc or not category or not amount:
        messagebox.showerror("Input Error", "All fields are required.")
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Input Error", "Amount must be a number.")
        return

    expenses.append((desc, category, amount))
    update_expense_list()
    update_total()

    desc_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

def delete_expense():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showwarning("Selection Error", "Please select an expense to delete.")
        return

    # Get index of selected item
    item_index = int(tree.item(selected_item)["values"][0]) - 1  # the first column is the index
    del expenses[item_index]  # remove from list

    update_expense_list()
    update_total()

def update_expense_list():
    for row in tree.get_children():
        tree.delete(row)
    for i, (desc, category, amount) in enumerate(expenses, start=1):
        tree.insert("", "end", values=(i, desc, category, f"${amount:.2f}"))

def update_total():
    total = sum(amount for _, _, amount in expenses)
    total_label.config(text=f"Total: ${total:.2f}")

# Input Fields
tk.Label(root, text="Description", bg="white").pack()
desc_entry = tk.Entry(root, width=40)
desc_entry.pack()

tk.Label(root, text="Category", bg="white").pack()
category_entry = tk.Entry(root, width=40)
category_entry.pack()

tk.Label(root, text="Amount ($)", bg="white").pack()
amount_entry = tk.Entry(root, width=40)
amount_entry.pack()

# Buttons
btn_frame = tk.Frame(root, bg="white")
btn_frame.pack(pady=10)

add_btn = tk.Button(btn_frame, text="Add Expense", command=add_expense, bg="#4CAF50", fg="white")
add_btn.grid(row=0, column=0, padx=5)

delete_btn = tk.Button(btn_frame, text="Delete Selected", command=delete_expense, bg="#F44336", fg="white")
delete_btn.grid(row=0, column=1, padx=5)

# Expense Table
columns = ("#", "Description", "Category", "Amount")
tree = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
tree.pack(pady=10, fill="x")

# Total
total_label = tk.Label(root, text="Total: $0.00", font=("Arial", 12, "bold"), bg="white", fg="green")
total_label.pack(pady=10)

root.mainloop()

