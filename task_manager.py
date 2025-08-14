from database import get_connection
from datetime import datetime


def add_task(title, description, due_date, priority='普通'):
    if not title.strip():
        raise ValueError("標題不能為空")
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("日期格式錯誤，請使用 YYYY-MM-DD")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tasks (title, description, due_date, priority) VALUES (?, ?, ?, ?)",
        (title, description, due_date, priority)
    )
    conn.commit()
    conn.close()


def delete_task(task_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    conn.commit()
    conn.close()


def mark_completed(task_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE tasks SET status='完成' WHERE id=?", (task_id,))
    conn.commit()
    conn.close()


def search_tasks_by_title(title):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks WHERE title LIKE ?", ('%' + title + '%',))
    results = cursor.fetchall()
    conn.close()
    return results


def search_tasks_by_date(due_date):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks WHERE due_date=?", (due_date,))
    results = cursor.fetchall()
    conn.close()
    return results


def get_all_tasks(order_by="due_date"):
    conn = get_connection()
    cursor = conn.cursor()
    query = f"SELECT * FROM tasks ORDER BY {order_by}"
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results