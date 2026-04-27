from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)
tasks = []

html = """
<h1>Python Todo App</h1>

<form action="/add" method="POST">
    <input type="text" name="task" placeholder="Enter task" required>
    <button type="submit">Add Task</button>
</form>

<ul>
{% for task in tasks %}
    <li>{{ task }} <a href="/delete/{{ loop.index0 }}">Delete</a></li>
{% endfor %}
</ul>
"""

@app.route("/")
def home():
    return render_template_string(html, tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    task = request.form.get("task")
    tasks.append(task)
    return redirect("/")

@app.route("/delete/<int:index>")
def delete(index):
    if index < len(tasks):
        tasks.pop(index)
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)