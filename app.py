from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)
tasks = []

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>To-Do AI Assistant</title>
</head>
<body>
    <h1>To-Do AI Assistant 🚀</h1>

    <form method="POST" action="/add">
        <input type="text" name="task" placeholder="Enter task" required>
        <button type="submit">Add Task</button>
    </form>

    <h2>Tasks:</h2>
    <ul>
    {% for task in tasks %}
        <li>{{task}}</li>
    {% endfor %}
    </ul>
</body>
</html>
"""

@app.route("/", methods=["GET"])
def home():
    return render_template_string(HTML, tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    task = request.form.get("task")
    tasks.append(task)
    return home()

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
