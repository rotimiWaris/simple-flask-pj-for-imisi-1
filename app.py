from flask import Flask, render_template, request, redirect, url_for, flash
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret")

# In-memory storage
tasks = []
task_id_counter = 1

@app.route("/")
def index():
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["GET", "POST"])
def add_task():
    global task_id_counter
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        priority = request.form.get("priority", "Medium")
        if not title:
            flash("Task title is required.")
            return redirect(url_for("add_task"))
        tasks.append({"id": task_id_counter, "title": title, "priority": priority, "done": False})
        task_id_counter += 1
        flash("Task added successfully!")
        return redirect(url_for("index"))
    return render_template("add_task.html")

@app.route("/complete/<int:task_id>")
def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            break
    flash("Task marked as complete.")
    return redirect(url_for("index"))

@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    flash("Task deleted.")
    return redirect(url_for("index"))

if __name__ == '__main__':
    app.run(debug=True)
