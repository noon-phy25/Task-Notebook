"""
Flask To-Do App
================
تطبيق ويب لإدارة المهام: إضافة، تعديل، حذف، تحديد كمنجزة،
مع أولويات، وتاريخ ووقت الاستحقاق، وتصفية حسب الحالة.
"""

import sqlite3
from datetime import datetime
from pathlib import Path

from flask import Flask, render_template, request, redirect, url_for, flash

BASE_DIR = Path(__file__).parent
DB_PATH = BASE_DIR / "todo.db"

app = Flask(__name__)
app.secret_key = "dev-secret-key-change-in-production"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            priority TEXT NOT NULL DEFAULT 'متوسطة',
            due_date TEXT,
            due_time TEXT,
            is_done INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def index():
    status_filter = request.args.get("status", "all")  # all | active | done
    conn = get_db()

    query = "SELECT * FROM tasks"
    if status_filter == "active":
        query += " WHERE is_done = 0"
    elif status_filter == "done":
        query += " WHERE is_done = 1"
    query += " ORDER BY is_done ASC, due_date IS NULL, due_date ASC, id DESC"

    tasks = conn.execute(query).fetchall()

    total = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
    done_count = conn.execute("SELECT COUNT(*) FROM tasks WHERE is_done = 1").fetchone()[0]
    conn.close()

    return render_template(
        "index.html",
        tasks=tasks,
        status_filter=status_filter,
        total=total,
        done_count=done_count,
        today=datetime.now().strftime("%Y-%m-%d"),
    )


@app.route("/add", methods=["GET", "POST"])
def add_task():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        priority = request.form.get("priority", "متوسطة")
        due_date = request.form.get("due_date") or None
        due_time = request.form.get("due_time") or None

        if not title:
            flash("عنوان المهمة مطلوب!", "danger")
            return redirect(url_for("add_task"))

        conn = get_db()
        conn.execute(
            "INSERT INTO tasks (title, description, priority, due_date, due_time, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            (title, description, priority, due_date, due_time, datetime.now().strftime("%Y-%m-%d %H:%M")),
        )
        conn.commit()
        conn.close()
        flash("تمت إضافة المهمة بنجاح ✅", "success")
        return redirect(url_for("index"))

    return render_template("add.html")


@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):
    conn = get_db()
    task = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()

    if task is None:
        conn.close()
        flash("المهمة غير موجودة", "danger")
        return redirect(url_for("index"))

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        priority = request.form.get("priority", "متوسطة")
        due_date = request.form.get("due_date") or None
        due_time = request.form.get("due_time") or None

        if not title:
            flash("عنوان المهمة مطلوب!", "danger")
            return redirect(url_for("edit_task", task_id=task_id))

        conn.execute(
            "UPDATE tasks SET title=?, description=?, priority=?, due_date=?, due_time=? WHERE id=?",
            (title, description, priority, due_date, due_time, task_id),
        )
        conn.commit()
        conn.close()
        flash("تم تحديث المهمة ✏️", "success")
        return redirect(url_for("index"))

    conn.close()
    return render_template("add.html", task=task)


@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle_task(task_id):
    conn = get_db()
    task = conn.execute("SELECT is_done FROM tasks WHERE id = ?", (task_id,)).fetchone()
    if task is not None:
        new_status = 0 if task["is_done"] else 1
        conn.execute("UPDATE tasks SET is_done = ? WHERE id = ?", (new_status, task_id))
        conn.commit()
    conn.close()
    return redirect(url_for("index", status=request.args.get("status", "all")))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    conn = get_db()
    conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    flash("تم حذف المهمة 🗑️", "info")
    return redirect(url_for("index", status=request.args.get("status", "all")))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)