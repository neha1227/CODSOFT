import tkinter as tk
from tkinter import messagebox
import json

def register():
    username=username_entry.get()
    password=password_entry.get()

    if username == "" or password == "":
        messagebox.showerror("Error","Please fill all fields")
        return
    try:
        with open("users.json","r") as file:
            users = json.load(file)
    except:
        users={}
    if username in users:
        messagebox.showerror("Error","User already exists")
        return
    users[username] = {
        "password": password,
        "tasks": []
    }
    with open("users.json", "w") as file:
        json.dump(users, file, indent=4)
    messagebox.showinfo("Success", "Registration Successful")
    username_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)

def login():
    username = username_entry.get()
    password = password_entry.get()
    try:
        with open("users.json", "r") as file:
            users = json.load(file)
    except:
        users = {}
    if username in users and users[username]["password"] == password:

        messagebox.showinfo("Success",f"Welcome {username}")
        dashboard(username)
    else:
        messagebox.showerror("Error","Invalid Username or Password")

def add_task(task_entry, task_listbox,username):
    task = task_entry.get()
    if task != "":
        task_listbox.insert(tk.END, task)
            
        try:
            with open("users.json", "r") as file:
                users = json.load(file)
        except:
            users = {}
       
        with open("users.json", "w") as file:
            json.dump(users, file, indent=4)

def delete_task(task_listbox,username):
    try:
        selected = task_listbox.curselection()[0]
        task=task_listbox.get(selected)
        task_listbox.delete(selected)
        with open("users.json", "r") as file:
            users = json.load(file)
        users[username]["tasks"].remove(task)
        with open("users.json", "w") as file:
            json.dump(users, file, indent=4)
    except:
        messagebox.showerror("Error", "Select a task")

def complete_task(task_listbox):
    try:
        selected = task_listbox.curselection()[0]
        task = task_listbox.get(selected)
        task_listbox.delete(selected)
        task_listbox.insert(selected, "✓ " + task)
    except:
        messagebox.showerror("Error", "Select a task")

def dashboard(username):
    dashboard_window = tk.Toplevel(root)
    dashboard_window.title("Dashboard")
    dashboard_window.geometry("500x400")

    welcome = tk.Label(dashboard_window,text=f"Welcome, {username}",font=("Arial", 16, "bold"))
    welcome.pack(pady=10)
    task_entry = tk.Entry(dashboard_window,width=40)
    task_entry.pack(pady=10)
    task_listbox = tk.Listbox(dashboard_window,width=50,height=10)
    task_listbox.pack(pady=10)
    try:
        with open("users.json","r") as file:
            users=json.load(file)
        for task in users[username]["tasks"]:
            task_listbox.insert(tk.END, task)
    except:
        pass
    add_button = tk.Button(dashboard_window,text="Add Task",command=lambda:add_task(task_entry,task_listbox,username))
    add_button.pack()

    delete_button=tk.Button(dashboard_window,text="Delete Task",command=lambda:delete_task(task_listbox,username))
    delete_button.pack(pady=5)
    complete_button = tk.Button(dashboard_window,text="Complete Task",command=lambda: complete_task(task_listbox))
    complete_button.pack(pady=5)
    logout_button = tk.Button(dashboard_window,text="Logout",command=dashboard_window.destroy)
    logout_button.pack(pady=5)

    
root=tk.Tk()
root.title("To-Do List Login")
root.geometry("400x300")
title=tk.Label(root,text="To-Do List",font=("Arial",20,"bold"))
title.pack(pady=20)
username_label = tk.Label(root,text="Username")
username_label.pack()
username_entry = tk.Entry(root,width=30)
username_entry.pack(pady=5)
password_label = tk.Label(root,text="Password")
password_label.pack()
password_entry = tk.Entry(root,width=30,show="*")
password_entry.pack(pady=5)
login_button = tk.Button(root,text="Login",width=15,command=login)
login_button.pack(pady=10)
register_button = tk.Button(root,text="Register",width=15,command=register)
register_button.pack()
root.mainloop()