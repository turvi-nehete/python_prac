# Create a basic login form GUI with: 
# 1. Username and password entry fields. 
# 2. A "Login" button that shows a message like “Login Successful” on clicking. 
 # Use Label, Entry, and Button widgets. 
# Display feedback using messagebox. 

import tkinter as tk
from tkinter import messagebox #popup messages

def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == "" or password == "":
        messagebox.showerror("Error", "Please enter username and password")
    else:
        messagebox.showinfo("Login", "Login Successful")

root = tk.Tk()
root.title("Login Form")

tk.Label(root, text="Username").pack()
username_entry = tk.Entry(root)
username_entry.pack()

tk.Label(root, text="Password").pack()
password_entry = tk.Entry(root, show="*")
password_entry.pack()

tk.Button(root, text="Login", command=login).pack()

root.mainloop()
