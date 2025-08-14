from database import initialize_db
from task_manager import *
from utils import display_tasks, export_tasks_to_csv

def main_menu():
    print("\n===== Todo App =====")
    print("1. 新增任務")
    print("2. 刪除任務")
    print("3. 搜尋任務 (標題)")
    print("4. 搜尋任務 (日期)")
    print("5. 標記任務完成")
    print("6. 查看所有任務")
    print("7. 輸出 CSV 報表")
    print("0. 離開")

def main():
    initialize_db()
    while True:
        main_menu()
        choice = input("請選擇功能: ").strip()
        if choice == '1':
            title = input("輸入標題: ")
            desc = input("輸入描述: ")
            due = input("輸入截止日期 YYYY-MM-DD: ")
            priority = input("輸入優先順序（高/普通/低）: ") or "普通"
            try:
                add_task(title, desc, due, priority)
                print("新增任務成功！")
            except Exception as e:
                print(f"錯誤: {e}")
        elif choice == '2':
            task_id = input("輸入要刪除的任務 ID: ")
            delete_task(task_id)
            print("刪除成功！")
        elif choice == '3':
            title = input("輸入標題關鍵字: ")
            results = search_tasks_by_title(title)
            display_tasks(results)
        elif choice == '4':
            due = input("輸入日期 YYYY-MM-DD: ")
            results = search_tasks_by_date(due)
            display_tasks(results)
        elif choice == '5':
            task_id = input("輸入要標記完成的任務 ID: ")
            mark_completed(task_id)
            print("標記完成！")
        elif choice == '6':
            print("\n排序選項: 1. 日期 2. 優先順序 3. ID")
            sort_choice = input("請選排序方式: ").strip()
            if sort_choice == '2':
                tasks = get_all_tasks(order_by="priority")
            elif sort_choice == '3':
                tasks = get_all_tasks(order_by="id")
            else:
                tasks = get_all_tasks(order_by="due_date")
            display_tasks(tasks)
        elif choice == '7':
            tasks = get_all_tasks()
            print("篩選 CSV 報表: 1. 全部 2. 完成 3. 未完成")
            csv_choice = input("請選擇: ").strip()
            if csv_choice == '2':
                export_tasks_to_csv(tasks, status_filter='完成')
            elif csv_choice == '3':
                export_tasks_to_csv(tasks, status_filter='未完成')
            else:
                export_tasks_to_csv(tasks)
        elif choice == '0':
            print("Bye!")
            break
        else:
            print("無效選項，請重新輸入！")

if __name__ == "__main__":
    main()