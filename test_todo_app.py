from database import initialize_db
from task_manager import add_task, mark_completed, get_all_tasks, delete_task
from utils import display_tasks, export_tasks_to_csv

# 清空所有任務
def clear_all_tasks():
    tasks = get_all_tasks()
    for t in tasks:
        delete_task(t[0])
    print(f"已清空 {len(tasks)} 筆舊任務")

# 初始化測試資料
def seed_tasks():
    tasks_data = [
        ("買牛奶", "超市購物", "2025-08-15", "普通"),
        ("寫報告", "完成 Python 專案報告", "2025-08-20", "高"),
        ("運動", "跑步 30 分鐘", "2025-08-16", "低"),
        ("閱讀書籍", "每天閱讀 20 頁", "2025-08-18", "普通"),
    ]
    for t in tasks_data:
        try:
            add_task(*t)
        except Exception as e:
            print(f"新增任務錯誤: {e}")

# 測試流程
if __name__ == "__main__":
    initialize_db()  # ← 一定要先建立資料表

    print("=== 清空舊任務 ===")
    clear_all_tasks()

    print("\n=== 新增測試任務 ===")
    seed_tasks()

    print("\n=== 查看所有任務 ===")
    all_tasks = get_all_tasks()
    display_tasks(all_tasks)

    print("\n=== 標記第一個任務完成 ===")
    if all_tasks:
        first_id = all_tasks[0][0]
        mark_completed(first_id)

    print("\n=== 查看更新後任務 ===")
    updated_tasks = get_all_tasks()
    display_tasks(updated_tasks)

    print("\n=== 匯出 CSV 報表 ===")
    export_tasks_to_csv(updated_tasks)
