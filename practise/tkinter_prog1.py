import tkinter as tk
from tkinter import messagebox

def add_no():
    if entry1.get()=="" or entry2.get()=="":
        messagebox.showerror("error","enter some value")
    else:
        num1=int(entry1.get())
        num2=int(entry2.get())
        result_label.config(text="sum:" + str(num1+num2))


root=tk.Tk()
root.title("Addition App")

tk.Label(root,text="enter first no.").pack()
entry1=tk.Entry(root)
entry1.pack()

tk.Label(root,text="enter no. 2").pack()
entry2=tk.Entry(root)
entry2.pack()

tk.Button(root, text="add",command=add_no).pack()

result_label=tk.Label(root,text="result")
result_label.pack()

root.mainloop()
