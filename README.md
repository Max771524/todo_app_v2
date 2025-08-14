# Todo App CLI (Python + SQLite)

這是一個使用 Python 和 SQLite 製作的 CLI Todo App，  

---

## 功能

1. **新增任務**：輸入標題、描述、截止日期與優先順序  
2. **刪除任務**：依 ID 刪除任務  
3. **搜尋任務**：可依標題或日期搜尋  
4. **標記任務完成**  
5. **查看所有任務**：彩色顯示完成/未完成，支援依日期、優先順序或 ID 排序  
6. **輸出 CSV 報表**：自動加上日期檔名，可依完成狀態篩選  
7. **錯誤處理**：防止空白輸入或錯誤格式日期  

---

## 使用方式

1. **安裝套件**

         
    tabulate

    colorama


2. **專案結構**

    todo_app_v2/

        database.py       # 資料庫初始化

        task_manager.py   # 任務管理功能

        utils.py          # CLI 顯示與 CSV 輸出

        main.py           # 主程式 CLI

        test_todo_app.py  # 測試程式
