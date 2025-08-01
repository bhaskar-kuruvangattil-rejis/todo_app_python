import json
import os
from datetime import datetime
from typing import List, Dict, Any

class TodoApp:
    def __init__(self, data_file: str = "todos.json"):
        self.data_file = data_file
        self.todos = self.load_todos()

    def load_todos(self) -> List[Dict[str, Any]]:
        """Load todos from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                return []
        return []

    def save_todos(self) -> None:
        """Save todos to JSON file"""
        with open(self.data_file, 'w') as f:
            json.dump(self.todos, f, indent=2)

    def add_todo(self, task: str, priority: str = "medium") -> None:
        """Add a new todo item"""
        todo = {
            "id": len(self.todos) + 1,
            "task": task,
            "completed": False,
            "priority": priority.lower(),
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.todos.append(todo)
        self.save_todos()
        print(f"✅ Added: '{task}' with {priority} priority")

    def view_todos(self, show_completed: bool = True) -> None:
        """Display all todos"""
        if not self.todos:
            print("📝 No todos found. Add some tasks to get started!")
            return

        print("\n" + "="*60)
        print("📋 YOUR TODO LIST")
        print("="*60)

        # Sort by priority and completion status
        priority_order = {"high": 0, "medium": 1, "low": 2}
        sorted_todos = sorted(
            self.todos, 
            key=lambda x: (x["completed"], priority_order.get(x["priority"], 1))
        )

        for todo in sorted_todos:
            if not show_completed and todo["completed"]:
                continue

            status = "✅" if todo["completed"] else "⭕"
            priority_icon = {"high": "🔴", "medium": "🟡", "low": "🟢"}.get(todo["priority"], "⚪")
            
            print(f"{status} [{todo['id']:2d}] {priority_icon} {todo['task']}")
            if todo["completed"]:
                print(f"    └─ Completed")
            else:
                print(f"    └─ Created: {todo['created_at']}")

        print("="*60)

    def complete_todo(self, todo_id: int) -> None:
        """Mark a todo as completed"""
        for todo in self.todos:
            if todo["id"] == todo_id:
                if todo["completed"]:
                    print(f"⚠️  Task '{todo['task']}' is already completed!")
                else:
                    todo["completed"] = True
                    todo["completed_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    self.save_todos()
                    print(f"🎉 Completed: '{todo['task']}'")
                return
        print(f"❌ Todo with ID {todo_id} not found!")

    def delete_todo(self, todo_id: int) -> None:
        """Delete a todo item"""
        for i, todo in enumerate(self.todos):
            if todo["id"] == todo_id:
                deleted_task = todo["task"]
                self.todos.pop(i)
                # Reassign IDs to maintain sequence
                for j, remaining_todo in enumerate(self.todos):
                    remaining_todo["id"] = j + 1
                self.save_todos()
                print(f"🗑️  Deleted: '{deleted_task}'")
                return
        print(f"❌ Todo with ID {todo_id} not found!")

    def clear_completed(self) -> None:
        """Remove all completed todos"""
        initial_count = len(self.todos)
        self.todos = [todo for todo in self.todos if not todo["completed"]]
        
        # Reassign IDs
        for i, todo in enumerate(self.todos):
            todo["id"] = i + 1
        
        removed_count = initial_count - len(self.todos)
        self.save_todos()
        
        if removed_count > 0:
            print(f"🧹 Cleared {removed_count} completed task(s)")
        else:
            print("ℹ️  No completed tasks to clear")

    def show_stats(self) -> None:
        """Show todo statistics"""
        if not self.todos:
            print("📊 No tasks to analyze")
            return

        total = len(self.todos)
        completed = sum(1 for todo in self.todos if todo["completed"])
        pending = total - completed
        
        priority_counts = {"high": 0, "medium": 0, "low": 0}
        for todo in self.todos:
            if not todo["completed"]:
                priority_counts[todo["priority"]] += 1

        print("\n" + "="*40)
        print("📊 TODO STATISTICS")
        print("="*40)
        print(f"Total tasks:     {total}")
        print(f"Completed:       {completed}")
        print(f"Pending:         {pending}")
        print(f"Completion rate: {(completed/total*100):.1f}%" if total > 0 else "Completion rate: 0%")
        print("\nPending by priority:")
        print(f"  🔴 High:   {priority_counts['high']}")
        print(f"  🟡 Medium: {priority_counts['medium']}")
        print(f"  🟢 Low:    {priority_counts['low']}")
        print("="*40)

def show_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print("🚀 TODO LIST MANAGER")
    print("="*50)
    print("1. Add todo")
    print("2. View all todos")
    print("3. View pending todos only")
    print("4. Complete todo")
    print("5. Delete todo")
    print("6. Clear completed todos")
    print("7. Show statistics")
    print("8. Exit")
    print("="*50)

def main():
    """Main application loop"""
    app = TodoApp()
    
    print("🎯 Welcome to your Personal Todo Manager!")
    
    while True:
        show_menu()
        choice = input("Choose an option (1-8): ").strip()
        
        if choice == "1":
            task = input("Enter task description: ").strip()
            if task:
                priority = input("Priority (high/medium/low) [default: medium]: ").strip() or "medium"
                if priority.lower() in ["high", "medium", "low"]:
                    app.add_todo(task, priority)
                else:
                    print("⚠️  Invalid priority. Using 'medium' as default.")
                    app.add_todo(task, "medium")
            else:
                print("❌ Task description cannot be empty!")
        
        elif choice == "2":
            app.view_todos(show_completed=True)
        
        elif choice == "3":
            app.view_todos(show_completed=False)
        
        elif choice == "4":
            try:
                todo_id = int(input("Enter todo ID to complete: "))
                app.complete_todo(todo_id)
            except ValueError:
                print("❌ Please enter a valid number!")
        
        elif choice == "5":
            try:
                todo_id = int(input("Enter todo ID to delete: "))
                confirm = input(f"Are you sure you want to delete todo #{todo_id}? (y/N): ")
                if confirm.lower() == 'y':
                    app.delete_todo(todo_id)
                else:
                    print("❌ Deletion cancelled")
            except ValueError:
                print("❌ Please enter a valid number!")
        
        elif choice == "6":
            confirm = input("Clear all completed todos? (y/N): ")
            if confirm.lower() == 'y':
                app.clear_completed()
            else:
                print("❌ Operation cancelled")
        
        elif choice == "7":
            app.show_stats()
        
        elif choice == "8":
            print("👋 Thank you for using Todo Manager! Stay productive!")
            break
        
        else:
            print("❌ Invalid choice! Please select 1-8.")

if __name__ == "__main__":
    main()