"""
Simple To-Do Application using Python OOP concepts.

Reference style:
- Separate classes with clear responsibilities
- Menu-driven main loop
- Simple methods for each action
- No external libraries required
"""


class Task:
    """Represents a single task."""

    def __init__(self, title, completed=False):
        self.title = title
        self.completed = completed

    def mark_complete(self):
        self.completed = True

    def mark_pending(self):
        self.completed = False

    def update_title(self, new_title):
        self.title = new_title

    def __str__(self):
        status = "Done" if self.completed else "Pending"
        return f"[{status}] {self.title}"


class TodoList:
    """Manages all tasks."""

    def __init__(self):
        self.tasks = []

    def add_task(self, title):
        task = Task(title)
        self.tasks.append(task)
        print("Task added successfully.")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return

        print("\nYour Tasks:")
        for index, task in enumerate(self.tasks, start=1):
            print(f"{index}. {task}")

    def complete_task(self, task_number):
        if self.is_valid_task_number(task_number):
            self.tasks[task_number - 1].mark_complete()
            print("Task marked as completed.")
        else:
            print("Invalid task number.")

    def mark_task_pending(self, task_number):
        if self.is_valid_task_number(task_number):
            self.tasks[task_number - 1].mark_pending()
            print("Task marked as pending.")
        else:
            print("Invalid task number.")

    def update_task(self, task_number, new_title):
        if self.is_valid_task_number(task_number):
            self.tasks[task_number - 1].update_title(new_title)
            print("Task updated successfully.")
        else:
            print("Invalid task number.")

    def delete_task(self, task_number):
        if self.is_valid_task_number(task_number):
            removed_task = self.tasks.pop(task_number - 1)
            print(f"Deleted task: {removed_task.title}")
        else:
            print("Invalid task number.")

    def is_valid_task_number(self, task_number):
        return 1 <= task_number <= len(self.tasks)


class TodoApp:
    """Handles menu and user interaction."""

    def __init__(self):
        self.todo_list = TodoList()

    def display_menu(self):
        print("\n===== TO-DO APPLICATION =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Mark Task as Pending")
        print("5. Update Task")
        print("6. Delete Task")
        print("7. Exit")

    def get_task_number(self):
        try:
            return int(input("Enter task number: "))
        except ValueError:
            print("Please enter a valid number.")
            return -1

    def run(self):
        while True:
            self.display_menu()
            choice = input("Enter your choice: ")

            if choice == "1":
                title = input("Enter task title: ").strip()
                if title:
                    self.todo_list.add_task(title)
                else:
                    print("Task title cannot be empty.")

            elif choice == "2":
                self.todo_list.view_tasks()

            elif choice == "3":
                task_number = self.get_task_number()
                self.todo_list.complete_task(task_number)

            elif choice == "4":
                task_number = self.get_task_number()
                self.todo_list.mark_task_pending(task_number)

            elif choice == "5":
                task_number = self.get_task_number()
                new_title = input("Enter new task title: ").strip()
                if new_title:
                    self.todo_list.update_task(task_number, new_title)
                else:
                    print("Task title cannot be empty.")

            elif choice == "6":
                task_number = self.get_task_number()
                self.todo_list.delete_task(task_number)

            elif choice == "7":
                print("Thank you for using the To-Do Application.")
                break

            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    app = TodoApp()
    app.run()
