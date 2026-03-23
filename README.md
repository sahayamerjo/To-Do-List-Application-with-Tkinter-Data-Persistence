# 📝 To-Do List Application with Tkinter & Data Persistence

## 📌 Overview

This project is a desktop-based To-Do List application built using Python and Tkinter. It helps users manage daily tasks efficiently through a simple and interactive graphical user interface (GUI).

The application supports task operations such as adding, viewing, editing, and deleting tasks. It also includes data persistence using both text files and MySQL database integration.

## 🎯 Features

* ➕ Add new tasks with title and description
* 👀 View task details
* ✏️ Edit existing tasks
* 🗑️ Delete tasks
* 💾 Save tasks to a text file
* 🗄️ Store tasks in MySQL database
* 📜 Scrollable task list interface
* 🎨 Clean and user-friendly GUI

## 📂 Project Structure

to-do-list/
│
├── tasks.txt                         # Task storage (file-based)
├── To do list.py                     # MySQL-based application
├── To Do List Saving into text.py    # File-based application
├── README.md                         # Project documentation

## 🛠️ Technologies Used

* **Python**
* **Tkinter** (GUI development)
* **MySQL** (Database storage)
* **File Handling** (Text file storage)

## ⚙️ How It Works

### 1. File-Based Version

* Tasks are stored in a `.txt` file
* Data is read and written using file handling
* Suitable for simple local usage

### 2. MySQL-Based Version

* Tasks are stored in a MySQL database
* Uses SQL queries for CRUD operations
* More scalable and structured

## 🚀 Getting Started

### 🔹 Prerequisites

* Python installed
* MySQL installed (for database version)

### 🔹 Run File-Based Version

python "To Do List Saving into text.py"

### 🔹 Run MySQL-Based Version

1. Create database:

```
CREATE DATABASE todo_list;
```

2. Create table:

```
CREATE TABLE tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255),
    description TEXT
);
```

3. Update MySQL credentials in the script:

```
host="localhost",
user="root",
password=""
```

4. Run the application:

```
python "To do list.py"
```

---

## 📸 Application Highlights

* Interactive GUI built with Tkinter
* Scrollable task list for better usability
* Separate windows for adding and editing tasks
* Persistent storage for saving tasks

## 🔮 Future Improvements

* Add task deadlines and reminders
* Implement task priority levels
* Add search and filter functionality
* Export tasks to CSV/Excel
* Improve UI with modern frameworks
---

## ⭐ Acknowledgment

This project was developed to practice Python GUI development, file handling, and database integration concepts.
