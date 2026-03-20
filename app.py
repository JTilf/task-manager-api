# app.py - The main Flask application
from flask import Flask, jsonify, request
from tasks import TaskManager
from flask_cors import CORS

# Create the Flask application instance
app = Flask(__name__)
CORS(app)

# Create a single TaskManager to store our tasks
task_manager = TaskManager()

# GET /tasks - Return all tasks
@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(task_manager.get_all())

# GET /tasks - Return on task by ID
@app.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    task = task_manager.get_by_id(task_id)
    if task is None:
        return jsonify({'error': 'Task not found'}), 404
    return jsonify(task)

# POST /tasks - Create a new task
@app.route('/tasks', methods=['POST'])
def create_task():
    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({'error': 'Title is required'}), 400
    task = task_manager.create(data['title'], data.get('description', ''))
    return jsonify(task), 201

# Put /tasks/<id> - Update an existing task
@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    data = request.get_json()
    task = task_manager.update(task_id, data)
    if task is None:
        return jsonify({'error': 'Task not found'}), 404
    return jsonify(task)

# DELETE /tasks/<id> - Delete a task
@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    success = task_manager.delete(task_id)
    if not success:
        return jsonify({'error': 'Task not found'}), 404
    return jsonify({'message': 'Task deleted successfully.'})

# Health check endpoint - useful for Kubernetes liveness probes
@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy'})

# Start the server when this file is run directly
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)