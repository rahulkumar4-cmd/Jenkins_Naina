"""
Simple Flask Application - Task Manager
A beginner-friendly Flask app to demonstrate CI/CD with Jenkins
"""

from flask import Flask, render_template, request, jsonify
from datetime import datetime
import os

app = Flask(__name__)

# Simple in-memory storage (for demo purposes)
tasks = [
    {"id": 1, "title": "Learn Flask", "status": "completed", "created_at": "2026-05-20"},
    {"id": 2, "title": "Setup Jenkins", "status": "in-progress", "created_at": "2026-05-21"},
    {"id": 3, "title": "Deploy to Production", "status": "pending", "created_at": "2026-05-22"}
]

task_id_counter = 4


@app.route('/')
def home():
    """Home page - Display all tasks"""
    return render_template('index.html', tasks=tasks)


@app.route('/health')
def health():
    """Health check endpoint - for monitoring"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }), 200


@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """API endpoint to get all tasks"""
    return jsonify({"tasks": tasks}), 200


@app.route('/api/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """API endpoint to get a specific task"""
    task = next((t for t in tasks if t['id'] == task_id), None)
    if task:
        return jsonify({"task": task}), 200
    return jsonify({"error": "Task not found"}), 404


@app.route('/api/tasks', methods=['POST'])
def create_task():
    """API endpoint to create a new task"""
    global task_id_counter

    data = request.get_json()

    if not data or 'title' not in data:
        return jsonify({"error": "Title is required"}), 400

    new_task = {
        "id": task_id_counter,
        "title": data['title'],
        "status": data.get('status', 'pending'),
        "created_at": datetime.now().strftime('%Y-%m-%d')
    }

    tasks.append(new_task)
    task_id_counter += 1

    return jsonify({"task": new_task, "message": "Task created successfully"}), 201


@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """API endpoint to update a task"""
    task = next((t for t in tasks if t['id'] == task_id), None)

    if not task:
        return jsonify({"error": "Task not found"}), 404

    data = request.get_json()

    if 'title' in data:
        task['title'] = data['title']
    if 'status' in data:
        task['status'] = data['status']

    return jsonify({"task": task, "message": "Task updated successfully"}), 200


@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """API endpoint to delete a task"""
    global tasks

    task = next((t for t in tasks if t['id'] == task_id), None)

    if not task:
        return jsonify({"error": "Task not found"}), 404

    tasks = [t for t in tasks if t['id'] != task_id]

    return jsonify({"message": "Task deleted successfully"}), 200


@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')


@app.errorhandler(404)
def not_found(error):
    """Custom 404 error handler"""
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """Custom 500 error handler"""
    return jsonify({"error": "Internal server error"}), 500


if __name__ == '__main__':
    # Development server configuration
    debug_mode = os.environ.get('FLASK_DEBUG', 'True') == 'True'
    port = int(os.environ.get('FLASK_PORT', 5000))

    print(f"""
    ╔═══════════════════════════════════════╗
    ║   Flask Task Manager App Started!    ║
    ╚═══════════════════════════════════════╝

    🌐 Running on: http://localhost:{port}
    🔧 Debug Mode: {debug_mode}
    📝 API Endpoints:
       - GET    /api/tasks
       - POST   /api/tasks
       - GET    /api/tasks/<id>
       - PUT    /api/tasks/<id>
       - DELETE /api/tasks/<id>

    💚 Health Check: http://localhost:{port}/health

    Press CTRL+C to stop
    """)

    app.run(debug=debug_mode, host='0.0.0.0', port=port)
