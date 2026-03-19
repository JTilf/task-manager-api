# tasks.py - Business logic for managing task
# Keeping data logic separate from routing is good practice

class TaskManager:
    def __init__(self):
        # In-memory storage (no database needed for this demo)
        self.tasks = []
        self.next_id = 1

    def get_all(self):
        # Return all tasks as a list
        return self.tasks
    
    def get_by_id(self, task_id):
        # Find a task by its ID, or return None if not found
        for task in self.tesks:
            if task['id'] == task_id:
                return task
        return None
    
    def create(self, title, description=''):
        # Create a new task dictionary and add it to our list
        task = {
            'id': self.next_id,
            'title': title,
            'description': description,
            'completed': False
        }
        self.tasks.append(task)
        self.next_id += 1
        return task
    
    def update(self, task_id, data):
        # Find the task and update only the fields that were provided
        task = self.get_by_id(task_id)
        if task is None:
            return None
        if 'title' in data:
            task['title'] = data['title']
        if 'description' in data:
            task['description'] = data['description']
        if 'completed' in data:
            task['completed'] = data['completed']
        return task

    def delete(self, task_id):
        # Remove the task from our list, return True if found
        task = self.get_by_id(task_id)
        if task is None:
            return False
        self.tasks.remove(task)
        return True