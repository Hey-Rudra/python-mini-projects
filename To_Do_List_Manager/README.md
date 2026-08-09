# To-Do List Manager

A simple command-line To-Do List Manager built with Python.

This project allows you to create, view, complete, and delete tasks. Tasks are saved to a text file so they remain available even after the program is closed.

## Features

* Add new tasks
* View all tasks
* Mark tasks as completed
* Delete tasks
* Save tasks permanently using a text file
* Load saved tasks when the program starts
* Handle invalid task numbers

## Menu

```text
1. Add Tasks
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit
```

## Example

```text
1. [ ] Learn Python
2. [✓] Finish Assignment
3. [ ] Push to GitHub
```

## How It Works

Tasks are stored in a Python dictionary:

```python
tasks = {
    "Learn Python": False,
    "Finish Assignment": True
}
```

* `False` means the task is incomplete.
* `True` means the task is completed.

The tasks are stored in `tasks.txt` so they can be loaded again when the program starts.

## Technologies Used

* Python
* Dictionaries
* Functions
* Loops
* Conditional Statements
* File Handling
* `enumerate()`

## Files

```text
To_Do_List_Manager/
│
├── To_Do_List_Manager.py
├── tasks.txt
└── README.md
```

## How to Run

Make sure Python is installed on your computer.

Run:

```bash
python To_Do_List_Manager.py
```

Then follow the menu displayed in the terminal.

## What I Learned

While building this project, I practiced:

* Working with dictionaries
* Reading and writing text files
* Using functions
* Using `enumerate()`
* Working with Boolean values
* Adding, updating, and deleting dictionary items
* Using loops and conditional statements
* Building a small command-line application

## Author

**Rudra**

Built as part of my Python learning journey.
