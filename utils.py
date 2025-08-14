import csv
from datetime import datetime
from tabulate import tabulate
from colorama import Fore, Style, init

init(autoreset=True)


def display_tasks(tasks):
    if not tasks:
        print("目前沒有任務")
        return

    table = []
    for t in tasks:
        status = str(t[4])
        color_status = Fore.GREEN + status if status == '完成' else Fore.YELLOW + status
        table.append([t[0], t[1], t[2], t[3], color_status, t[5]])

    headers = ["ID", "Title", "Description", "Due Date", "Status", "Priority"]
    print(tabulate(table, headers=headers, tablefmt="grid"))


def export_tasks_to_csv(tasks, filename=None, status_filter=None):
    filtered_tasks = tasks
    if status_filter:
        filtered_tasks = [t for t in tasks if t[4] == status_filter]

    if not filename:
        date_str = datetime.now().strftime("%Y%m%d")
        filename = f"tasks_{date_str}.csv"

    with open(filename, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Title", "Description", "Due Date", "Status", "Priority"])
        for t in filtered_tasks:
            writer.writerow(t)

    print(f"已輸出 {filename} 成功！")