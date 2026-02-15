import json
from app.utils import load_tasks, save_tasks

class TaskManager:
    def __init__(self):
        self.tasks = load_tasks()

    def add_task(self, title):
        self.tasks.append({"title": title, "completed": False})
        save_tasks(self.tasks)
        print("✅ Task added")

    def view_tasks(self):
        if not self.tasks:
            print("⚠️ No tasks found")
            return

        for i, task in enumerate(self.tasks, start=1):
            status = "✔️" if task["completed"] else "❌"
            print(f"{i}. {task['title']} [{status}]")

    def complete_task(self, index):
        try:
            self.tasks[index - 1]["completed"] = True
            save_tasks(self.tasks)
            print("🎉 Task marked as completed")
        except IndexError:
            print("❌ Invalid task number")
