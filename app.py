from flask import Flask, request, jsonify

app = Flask(__name__)
tasks = []

@app.route("/")
def home():
    return "To-Do AI Assistant Running 🚀"

@app.route("/add", methods=["POST"])
def add_task():
    task = request.json.get("task")
    tasks.append(task)
    return jsonify({"message": "Task added", "tasks": tasks})

@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)

@app.route("/delete", methods=["POST"])
def delete_task():
    task = request.json.get("task")
    if task in tasks:
        tasks.remove(task)
    return jsonify(tasks)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
