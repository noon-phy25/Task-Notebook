<img width="1376" height="768" alt="task" src="https://github.com/user-attachments/assets/bfc8bbe0-3119-4ff1-9b6e-749fe4eee428" />

## 📓 Task Notebook

<p align="center">
  <img src="YOUR_BANNER_IMAGE_URL_HERE.png" alt="Task Notebook Banner" width="800">
</p>

<p align="center">
    <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.x-blue.svg" alt="Python"></a>
    <a href="https://flask.palletsprojects.com/"><img src="https://img.shields.io/badge/Flask-3.x-green.svg" alt="Flask"></a>
    <img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License">
    <img src="https://img.shields.io/badge/Language-Arabic-red.svg" alt="Arabic Support">
</p>

Task Notebook is a simple yet powerful web-based task management application (To-Do List) built with Python using the Flask framework. It allows you to efficiently organize your daily tasks with support for priorities, due dates, and times.

The user interface is designed to be clean, fast, and user-friendly, with full Right-to-Left (RTL) support for the Arabic language.

---

## ✨ Key Features

*   **Full Task Management:** Create, Read, Update, and Delete tasks (CRUD).
*   **Priority Levels:** Assign priority levels (Low, Medium, High) to each task.
*   **Due Date & Time:** Organize tasks with specific deadlines down to the minute.
*   **Smart Filtering:** View tasks based on their status (All, Active, Completed) with a single click.
*   **Elegant UI:** Responsive design based on Bootstrap 5, featuring full RTL support.
*   **Live Statistics:** A dashboard displaying a summary of total tasks, completed tasks, and pending tasks.
*   **Visual Cues:** Task cards change colors based on priority and completion status.

---

## 📸 Screenshots

*(You can add screenshots of your application here)*

---

## 🛠️ Technologies Used

*   **Backend:** Python (Flask)
*   **Database:** SQLite (Lightweight and easy to set up)
*   **Frontend:** HTML5, CSS3, JavaScript, Jinja2 templates
*   **Styling:** Bootstrap 5
*   **Icons:** Emojis (for high compatibility and simplicity)

---

## 🚀 Getting Started

### Prerequisites
Before you begin, ensure you have the following installed on your machine:
*   Python (Version 3.x)

### Installation & Running Steps

1.  **Clone the Repository or Download Files:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/task-notebook.git](https://github.com/YOUR_USERNAME/task-notebook.git)
    cd task-notebook
    ```

2.  **Install Required Libraries (Flask only):**
    ```bash
    pip install Flask
    ```
    *(Note: The APScheduler and smtplib libraries were removed in the latest update to simplify the application).*

3.  **Run the Application:**
    ```bash
    python web.py
    ```
    *(You will see output in the terminal indicating the server is running at: `Running on http://127.0.0.1:5000`)*

4.  **Access the Application:**
    Open your web browser and navigate to the following address:
    `http://127.0.0.1:5000`

---

## 📂 Project Structure

```text
task-notebook/
│
├── web.py            # The main Flask application file (Backend logic & Database)
│
├── todo.db           # SQLite database (Created automatically on first run)
│
├── static/
│   └── style.css     # Custom additional styles
│
└── templates/
    ├── base.html     # The main common layout template
    ├── index.html    # The homepage (Displays tasks and statistics)
    └── add.html      # The page for adding and editing tasks
