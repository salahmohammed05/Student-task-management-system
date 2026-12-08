
from flask import Flask, request, redirect, url_for, render_template
import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)


# Database connection function
def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("host"),
        user=os.getenv("user"),
        password=os.getenv("password"),
        database=os.getenv("database")
    )


# Home page - Display tasks
@app.route("/")
def home():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM task")
        tasks = cursor.fetchall()
    finally:
        cursor.close()
        db.close()

    return render_template("index.html", tasks=tasks)


# Add task
@app.route("/add-task", methods=["POST"])
def add_task():
    task_name = request.form.get("task", "").strip()

    if not task_name:
        return redirect(url_for("home"))

    db = get_db_connection()
    cursor = db.cursor()

    try:
        cursor.execute(
            "INSERT INTO task (name, completed) VALUES (%s, %s)",
            (task_name, False)
        )
        db.commit()
    finally:
        cursor.close()
        db.close()

    return redirect(url_for("home"))


# Complete task
@app.route("/complete-task/<int:task_id>")
def complete_task(task_id):
    db = get_db_connection()
    cursor = db.cursor()

    try:
        cursor.execute(
            "UPDATE task SET completed=%s WHERE id=%s",
            (True, task_id)
        )
        db.commit()
    finally:
        cursor.close()
        db.close()

    return redirect(url_for("home"))


# Delete task
@app.route("/delete-task/<int:task_id>")
def delete_task(task_id):
    db = get_db_connection()
    cursor = db.cursor()

    try:
        cursor.execute(
            "DELETE FROM task WHERE id=%s",
            (task_id,)
        )
        db.commit()
    finally:
        cursor.close()
        db.close()

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
