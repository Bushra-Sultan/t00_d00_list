import tkinter as Tk
from tkinter import  messagebox

root = Tk.Tk()
root.title = ("To-do list")
root.geometry("200x250")

# func:1
def add_task():
    task = entry.get()
    if task != "":
        listbox.insert(Tk.END,task)
        entry.delete(0,Tk.END)
    else:
        messagebox.showwarning("warning","please enter a task")
        
# func:2
def delete_task():
    try:
        selected= listbox.curselection()
        listbox.delete(selected)
    except:
        messagebox.showwarning('warning','please select a task')


# func;3

def delete_all():
    listbox.delete(0,Tk.END)


# GUI
listbox = Tk.Listbox(root, width="20", height="5")
listbox.pack(pady=10)

entry = Tk.Entry()
entry.pack()

add_btn = Tk.Button(root,text="add task",command=add_task)
add_btn.pack(pady=7)

delete_btn = Tk.Button(root, text="Delete", command=delete_task)
delete_btn.pack(pady=5)

delete_all_btn=Tk.Button(root,text="delete all task", command=delete_all)
delete_all_btn.pack()


root.mainloop()