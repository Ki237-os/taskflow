from flask import Flask, render_template_string, request, redirect
import sqlite3
import os

app = Flask(__name__)
DB = os.path.join(os.path.dirname(__file__), "tasks.db")

def init_db():
    with sqlite3.connect(DB) as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                done INTEGER DEFAULT 0
            )
        """)
HTML = """
<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TaskFlow</title>
<style>
body{font-family:sans-serif;background:#f4f5fb;margin:0;padding:30px;color:#252640}
main{max-width:650px;margin:30px auto;background:white;padding:30px;border-radius:18px;box-shadow:0 5px 25px #ddd}
h1{color:#6654d9}
form{display:flex;gap:8px}
input{padding:13px;border:1px solid #ddd;border-radius:9px;flex:1;min-width:0}
button{padding:12px 18px;border:0;border-radius:9px;background:#6654d9;color:white;cursor:pointer}
.task{display:flex;align-items:center;gap:12px;padding:15px 0;border-bottom:1px solid #eee}
.task a{color:#6654d9;text-decoration:none}
.done{text-decoration:line-through;color:#aaa}
.delete{margin-left:auto;color:#e45b70!important}
</style>
</head>
<body>
<main>
<h1>✦ TaskFlow</h1>
<p>毎日のタスクをシンプルに管理しよう。</p>
<form action="/add" method="post">
<input name="title" placeholder="新しいタスクを入力..." required>
<button>追加する</button>
</form>
<h3>タスク一覧</h3>
{% for task in tasks %}
<div class="task">
<a href="/toggle/{{task[0]}}">☑</a>
<span class="{{'done' if task[2] else ''}}">{{task[1]}}</span>
<a class="delete" href="/delete/{{task[0]}}">削除</a>
</div>
{% else %}
<p>タスクはまだありません。</p>
{% endfor %}
</main>
</body>
</html>
"""

@app.route("/")
def index():
    init_db()
    with sqlite3.connect(DB) as con:
        tasks = con.execute("SELECT * FROM tasks ORDER BY id DESC").fetchall()
    return render_template_string(HTML, tasks=tasks)

@app.route("/add", methods=["POST"])
@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title", "").strip()
    if title:
        with sqlite3.connect(DB) as con:
            con.execute("INSERT INTO tasks(title) VALUES (?)", (title,))
    return redirect("/")

@app.route("/toggle/<int:task_id>")
def toggle(task_id):
    with sqlite3.connect(DB) as con:
        con.execute("UPDATE tasks SET done = 1 - done WHERE id = ?", (task_id,))
    return redirect("/")
with sqlite3.connect(DB) as con:
        con.execute("UPDATE tasks SET done = 1 - done WHERE id = ?", (task_id,))
    return redirect("/")

@app.route("/delete/<int:task_id>")
def delete(task_id):
    with sqlite3.connect(DB) as con:
        con.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    return redirect("/")
if __name__ == "__main__":
init_db()
app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
