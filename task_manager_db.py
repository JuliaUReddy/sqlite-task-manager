import sqlite3

conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

def init_db():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   name TEXT NOT NULL,
                   done INTEGER NOT NULL
    )
    """)
    conn.commit()

init_db()

def add_task(name):
    cursor.execute(
        "INSERT INTO tasks(name, done) VALUES (?,?)",
        (name,0)
    )
    conn.commit()
    print("Tasks added")

def view_tasks():
    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()

    if not rows:
        print("No task found")
        return
    for row in rows:
        status = "✅" if row[2]== 1 else "❌"
        print(f"{row[0]}. {row[1]}{status}")

def mark_done(task_id):
    cursor.execute("UPDATE tasks SET done = 1 WHERE id = ?", (task_id,))
    conn.commit()
    print("Task marked complete")

def delete_task(task_id):
    cursor.execute("DELETE FROM tasks where id = ?", (task_id,))
    conn.commit()
    print("The task is deleted")

while True:
    print("\n--- TASK MANAGER ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Done")
    print("4. Delete Task")
    print("5. Exit")    

    choice = input("Choose: ")
    if choice == "1":
        print("Enter 'done' when finished adding tasks.")
        while True:
            name = input("Task name: ")

            if name.lower() == "done":
                break

            add_task(name)


    elif choice == "2":
        view_tasks()

    elif choice == "3":
        view_tasks()
        print("Enter -1 when finished marking tasks.")

        while True:
            task_id = int(input("Task ID: "))

            if task_id == -1:
                break

            mark_done(task_id)

    elif choice == "4":
        view_tasks()
        print("Enter -1 when finished deleting tasks.")

        while True:
            task_id = int(input("Task ID: "))

            if task_id == -1:
                break

            delete_task(task_id)

    elif  choice == "5":
        break

    else:
        print("Invalid choice")


