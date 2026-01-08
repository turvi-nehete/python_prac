import tkinter as tk
from tkinter import messagebox

def login():
    username=username_entry.get()
    password=password_entry.get()

    if username =="" or password =="":
        messagebox.showerror("error","enter some vals")
    else :
        messagebox.showinfo("login","login succcessful")


root=tk.Tk()
root.title("login form")

tk.Label(root,text="username").pack()
username_entry=tk.Entry(root)
username_entry.pack()

tk.Label(root,text="password").pack()
password_entry=tk.Entry(root,show="*")
password_entry.pack()

tk.Button(root,text="login",command=login).pack()

root.mainloop()
