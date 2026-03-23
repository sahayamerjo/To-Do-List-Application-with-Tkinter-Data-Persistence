import tkinter as tk
from tkinter import messagebox
import os

tasks = []

FILE_NAME = r"D:\Scope India - Practice\OJT\To do list\tasks.txt"

# FILE FUNCTIONS 
def load_tasks():
    tasks.clear()
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            lines = file.readlines()

            for line in lines[2:]:   # Skip header
                if line.strip() == "":
                    continue

                # FIXED WIDTH PARSING
                task_id = line[0:10].strip()
                title = line[10:50].strip()
                description = line[50:].strip()

                task = {
                    "id": task_id,
                    "Title": title,
                    "Description": description
                }
                tasks.append(task)

    except FileNotFoundError:
        open(FILE_NAME, "w").close()

    refresh_tasks()


def save_tasks_to_file():
    with open(FILE_NAME, "w", encoding="utf-8") as file:

        # HEADER
        file.write(f"{'ID':<10}{'Title':<60}{'Description'}\n")
        file.write("-" * 190 + "\n")

        for task in tasks:
            desc = task["Description"].replace("\n", " ")
            file.write(f"{task['id']:<10}{task['Title']:<60}{desc}\n")

# MAIN WINDOW
root = tk.Tk()
root.title("To Do List")
root.geometry("700x600")
root.configure(bg="#2C2A3B")

main_frame = tk.Frame(root, bg="#060032", bd=2, relief="solid")
main_frame.place(relx=0.5, rely=0.5, anchor="center", width=800, height=600)

title = tk.Label(main_frame, text="TO DO LIST", font=("Calibri",20,"bold"),
                 fg="#ffffff", bg="#060032")
title.pack(pady=20)

# ADD SECTION 
top_frame = tk.Frame(main_frame, bg="#354665", relief="solid")
top_frame.pack()

task_entry = tk.Entry(top_frame, width=50, font=("Calibri",15,"bold"),
                      bg="#FFFFFF", fg="#000000")
task_entry.grid(row=0,column=0,padx=10,pady=10,ipady=6)

def add_task():
    title = task_entry.get()

    if title == "":
        messagebox.showwarning("Warning","Enter task title")
        return

    open_add_task_window(title)
    task_entry.delete(0,tk.END)

add_btn = tk.Button(top_frame, text="Add", bg="#ffffff", fg="black",
                    font=("Calibri",12,"bold"), width=10,command=add_task)
add_btn.grid(row=0,column=1,padx=5)

# TASK LIST 
task_label = tk.Label(main_frame, text="TASK LIST", font=("Calibri",18,"bold"),
                      bg="#060032", fg="white")
task_label.pack(pady=10)

# TASK FRAME
task_container = tk.Frame(main_frame, bg="#21173D")
task_container.pack(fill="both", expand=True, padx=40, pady=10)

canvas = tk.Canvas(task_container, bg="#21173D", highlightthickness=0)
canvas.pack(side="left", fill="both", expand=True)

scrollbar = tk.Scrollbar(task_container, orient="vertical", bg="#24154E", command=canvas.yview)
scrollbar.pack(side="right", fill="y")

canvas.configure(yscrollcommand=scrollbar.set)

task_frame = tk.Frame(canvas, bg="#21173D")
canvas_window = canvas.create_window((0,0), window=task_frame, anchor="nw")

def configure_scroll(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

task_frame.bind("<Configure>", configure_scroll)

def resize_frame(event):
    canvas.itemconfig(canvas_window, width=event.width)

canvas.bind("<Configure>", resize_frame)

def mouse_scroll(event):
    canvas.yview_scroll(int(-1*(event.delta/120)), "units")

canvas.bind("<Enter>", lambda e: canvas.bind_all("<MouseWheel>", mouse_scroll))
canvas.bind("<Leave>", lambda e: canvas.unbind_all("<MouseWheel>"))

# REFRESH TASKS 
def refresh_tasks():
    for widget in task_frame.winfo_children():
        widget.destroy()

    for index,task in enumerate(tasks):

        row = tk.Frame(task_frame, bg="#000000", bd=1, relief="solid")
        row.pack(fill="x",pady=5,padx=20)

        task_title = tk.Label(row, text=task["Title"], bg="#000000",
                         fg="white", font=("Calibri",11,"bold"))
        task_title.pack(side="left",padx=10,pady=8)

        edit_btn = tk.Button(row,text="Edit", font=("Calibri",10,"bold"), fg="red",
                             bg="#000000", bd=0, command=lambda i=index: edit_task(i))
        edit_btn.pack(side="right",padx=10)

        delete_btn = tk.Button(row, text="Delete", font=("Calibri",10,"bold"), fg="red",
                               bg="#000000", bd=0, command=lambda i=index: delete_task(i))
        delete_btn.pack(side="right", padx=10)

        view_btn = tk.Button(row, text="View", font=("Calibri",10,"bold"), fg="white",
                             bg="#000000", bd=0, command=lambda i=index: view_task(i))
        view_btn.pack(side="right",padx=10)

# DELETE 
def delete_task(index):
    tasks.pop(index)
    save_tasks_to_file()
    load_tasks()

# ADD TASK WINDOW

def open_add_task_window(title):

    win = tk.Toplevel(root)
    win.title("Add Task")
    win.geometry("500x400")
    win.configure(bg="#1c142b")

    tk.Label(win, text="Title", fg="white", bg="#1c142b",
             font=("Calibri",14,"bold")).pack(pady=10)

    title_entry = tk.Entry(win,width=55,font=("Calibri",12))
    title_entry.pack()
    title_entry.insert(0,title)

    tk.Label(win, text="Description", fg="white", bg="#1c142b",
             font=("Calibri",14,"bold")).pack(pady=10)

    desc = tk.Text(win,height=12,width=55)
    desc.pack()

    bottom = tk.Frame(win,bg="#1c142b")
    bottom.pack(pady=20)

    def save():
        t = title_entry.get()
        d = desc.get("1.0", tk.END)

        task_id = str(len(tasks) + 1)

        tasks.append({
            "id": task_id,
            "Title": t,
            "Description": d
        })

        save_tasks_to_file()
        load_tasks()
        win.destroy()

    discard = tk.Button(bottom,text="Discard",font=("Calibri",12,"bold"),command=win.destroy)
    discard.grid(row=0,column=0,padx=10)

    save_btn = tk.Button(bottom,text="Save",font=("Calibri",12,"bold"),command=save)
    save_btn.grid(row=0,column=1,padx=10)

# VIEW / EDIT
def open_task(index,edit=False):

    task = tasks[index]

    win = tk.Toplevel(root)
    win.title("Task Details")
    win.geometry("500x400")
    win.configure(bg="#1c142b")

    tk.Label(win, text="Title", fg="white", bg="#1c142b",
             font=("Calibri",14,"bold")).pack(pady=10)

    title_entry = tk.Entry(win,width=55,font=("Calibri",12))
    title_entry.pack()
    title_entry.insert(0,task["Title"])

    tk.Label(win, text="Description", fg="white", bg="#1c142b",
             font=("Calibri",14,"bold")).pack(pady=10)

    desc = tk.Text(win,height=12,width=55)
    desc.pack()
    desc.insert("1.0",task["Description"])

    if not edit:
        title_entry.config(state="disabled")
        desc.config(state="disabled")

    bottom = tk.Frame(win,bg="#1c142b")
    bottom.pack(pady=20)

    def save():
        tasks[index]["Title"] = title_entry.get()
        tasks[index]["Description"] = desc.get("1.0",tk.END)

        save_tasks_to_file()
        load_tasks()
        win.destroy()

    discard = tk.Button(bottom,text="Discard",font=("Calibri",12,"bold"),command=win.destroy)
    discard.grid(row=0,column=0,padx=10)

    if edit:
        save_btn = tk.Button(bottom,text="Save",font=("Calibri",12,"bold"),command=save)
        save_btn.grid(row=0,column=1,padx=10)

# VIEW & EDIT 

def view_task(index):
    open_task(index,False)

def edit_task(index):
    open_task(index,True)

# START

print("Saving to:", FILE_NAME)

load_tasks()
root.mainloop()