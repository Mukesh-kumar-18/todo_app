# ✅ To-Do Application using Python OOP

A simple console-based To-Do Application built using basic Python Object-Oriented Programming concepts. This project is beginner friendly and uses classes, objects, methods, lists, condition checking, and a menu-driven program flow.

---

## 📌 Project Idea

This application allows users to manage daily tasks from the terminal. Users can add tasks, view all tasks, mark tasks as completed, update tasks, delete tasks, and exit the application.

This project follows a simple class-based structure similar to a small game/application project where each class has a separate responsibility.

---

## ✨ Features

- Add a new task
- View all tasks
- Mark a task as completed
- Mark a completed task as pending again
- Update an existing task
- Delete a task
- Menu-driven console interface
- Input validation for invalid task numbers
- No external libraries required

---

## 🧠 OOP Concepts Used

| Concept | How it is used |
|--------|----------------|
| Class | `Task`, `TodoList`, and `TodoApp` are created as classes |
| Object | Objects are created from classes to run the application |
| Constructor | `__init__()` initializes task data and task list |
| Methods | Functions inside classes perform actions like add, delete, update, and complete |
| Encapsulation | Task-related data and actions are grouped inside classes |
| List of Objects | Multiple `Task` objects are stored inside a list |

---

## 🗂️ Project Structure

```text
todo-application/
│
├── todo_app.py        # Main Python application file
└── README.md          # Project documentation
```

---

## 🧱 Code Structure

The application is divided into three main classes:

| Class | Responsibility |
|------|----------------|
| `Task` | Stores a single task title and completion status |
| `TodoList` | Manages adding, viewing, updating, completing, and deleting tasks |
| `TodoApp` | Displays the menu and handles user input |

---

## ▶️ How to Run

### Prerequisite

Python 3 must be installed on your system.

### Run the Application

```bash
python todo_app.py
```

---

## 🖥️ Sample Output

```text
===== TO-DO APPLICATION =====
1. Add Task
2. View Tasks
3. Complete Task
4. Mark Task as Pending
5. Update Task
6. Delete Task
7. Exit
Enter your choice: 1
Enter task title: Complete Python assignment
Task added successfully.
```

Viewing tasks:

```text
Your Tasks:
1. [Pending] Complete Python assignment
```

After completing a task:

```text
Your Tasks:
1. [Done] Complete Python assignment
```

---

## 🧪 Example Usage

1. Choose option `1` to add a task.
2. Choose option `2` to view all tasks.
3. Choose option `3` to mark a task as completed.
4. Choose option `5` to update a task title.
5. Choose option `6` to delete a task.
6. Choose option `7` to exit.

---

## 📚 Learning Outcome

By completing this project, you will understand how to:

- Create classes and objects in Python
- Use constructors
- Store objects inside a list
- Write methods inside classes
- Build a simple menu-driven application
- Apply basic OOP design in a real project

---

## 🚀 Future Improvements

- Save tasks permanently using a file
- Add task priority
- Add due dates
- Search tasks
- Filter completed and pending tasks
- Build a GUI version using Tkinter

---

## 📄 License

This project is open source and free to use for learning purposes.
