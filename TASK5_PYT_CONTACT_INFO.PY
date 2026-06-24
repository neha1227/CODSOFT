import tkinter as tk
from tkinter import messagebox

contacts = []
selected_index = None

def is_valid_phone(phone):
    return phone.isdigit() and len(phone) == 10

def add_contact():
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()
    address = address_entry.get().strip()

    if name == "" or phone == "":
        messagebox.showwarning("Warning", "Name and Phone are required!")
        return

    if not is_valid_phone(phone):
        messagebox.showwarning("Invalid Phone", "Phone must be exactly 10 digits and numbers only!")
        return

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    })

    messagebox.showinfo("Success", "Contact Added Successfully!")
    clear_fields()
    view_contacts()

def view_contacts():
    listbox.delete(0, tk.END)
    for c in contacts:
        listbox.insert(tk.END, f"{c['name']} - {c['phone']}")

def load_contact():
    global selected_index
    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Select a contact first!")
        return

    selected_index = selected[0]
    contact = contacts[selected_index]

    clear_fields()

    name_entry.insert(0, contact["name"])
    phone_entry.insert(0, contact["phone"])
    email_entry.insert(0, contact["email"])
    address_entry.insert(0, contact["address"])

def update_contact():
    global selected_index

    if selected_index is None:
        messagebox.showwarning("Warning", "Load a contact first!")
        return

    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()
    address = address_entry.get().strip()

    if name == "" or phone == "":
        messagebox.showwarning("Warning", "Name and Phone cannot be empty!")
        return

    if not is_valid_phone(phone):
        messagebox.showwarning("Invalid Phone", "Phone must be exactly 10 digits and numbers only!")
        return

    contacts[selected_index] = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    messagebox.showinfo("Success", "Contact Updated Successfully!")
    clear_fields()
    view_contacts()
    selected_index = None

def delete_contact():
    global selected_index

    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Select a contact to delete!")
        return

    index = selected[0]
    del contacts[index]

    messagebox.showinfo("Deleted", "Contact Deleted!")
    view_contacts()
    clear_fields()
    selected_index = None

def search_contact():
    keyword = search_entry.get().lower()

    listbox.delete(0, tk.END)

    found = False

    for c in contacts:
        if keyword in c["name"].lower() or keyword in c["phone"]:
            listbox.insert(tk.END, f"{c['name']} - {c['phone']}")
            found = True

    if not found:
        messagebox.showinfo("Search Result", "Contact Not Found")

def clear_fields():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)

def clear_all():
    clear_fields()
    search_entry.delete(0, tk.END)
    view_contacts()

root = tk.Tk()
root.title("Contact Book")
root.geometry("500x600")

tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root, width=40)
name_entry.pack()

tk.Label(root, text="Phone").pack()
phone_entry = tk.Entry(root, width=40)
phone_entry.pack()

tk.Label(root, text="Email").pack()
email_entry = tk.Entry(root, width=40)
email_entry.pack()

tk.Label(root, text="Address").pack()
address_entry = tk.Entry(root, width=40)
address_entry.pack()

tk.Button(root, text="Add Contact", command=add_contact).pack(pady=3)
tk.Button(root, text="Update Contact", command=update_contact).pack(pady=3)
tk.Button(root, text="Delete Contact", command=delete_contact).pack(pady=3)
tk.Button(root, text="Load Selected Contact", command=load_contact).pack(pady=3)
tk.Button(root, text="View Contacts", command=view_contacts).pack(pady=3)
tk.Button(root, text="Clear", command=clear_all).pack(pady=3)

tk.Label(root, text="Search").pack()
search_entry = tk.Entry(root, width=40)
search_entry.pack()
tk.Button(root, text="Search Contact", command=search_contact).pack(pady=3)

listbox = tk.Listbox(root, width=50, height=12)
listbox.pack(pady=10)

root.mainloop()