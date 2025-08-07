from flask import Flask, render_template, request, redirect
import redis
import json

app = Flask(__name__)

# Connect to Redis
r = redis.Redis(host='localhost', port=6379, decode_responses=True)

TASKS_KEY = "tasks"

# Helper: Fetch tasks from Redis
def get_tasks():
    tasks_json = r.get(TASKS_KEY)
    return json.loads(tasks_json) if tasks_json else []

# Helper: Save tasks to Redis
def save_tasks(tasks):
    r.set(TASKS_KEY, json.dumps(tasks))

@app.route('/')
def index():
    tasks = get_tasks()
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    task = request.form.get('task')
    if task:
        tasks = get_tasks()
        tasks.append(task)
        save_tasks(tasks)
        print("Saved to Redis:", tasks) 
    return redirect('/')


@app.route('/delete/<int:task_id>', methods=['POST', 'DELETE'])
def delete_task(task_id):
    tasks = get_tasks()
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
        save_tasks(tasks)
        if request.method == 'POST':
            return redirect('/')
        return {'message': 'Task deleted'}, 200

    if request.method == 'POST':
        return redirect('/')
    return {'error': 'Invalid task ID'}, 400

if __name__ == '__main__':
    app.run(debug=True)