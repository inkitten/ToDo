#####################################
######## import ground ##############
from datetime import date
import sqlite3

#####################################

# connect sqlite database
conn = sqlite3.connect("tasks.db")
# create cursor
c = conn.cursor()
# create table structure if doesn't exist
c.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        created_date TEXT NOT NULL,
        tags TEXT,
        completed INTEGER DEFAULT 0
    )
""")
# commit structure to database
conn.commit()


def add_task():
    """
    Add a new task and push it to the database
    """
    task_title = input("Enter title: ")
    created_date = date.today().isoformat()
    tags = input("Enter tags (space separated): ")

    c.execute(
        """
        INSERT INTO tasks
            (title, created_date, tags)
        VALUES (?, ?, ?)
        """,
        (task_title, created_date, tags),
    )

    conn.commit()

    print("Task added.")


def show_tasks():
    """
    logs all the tasks from database
    """
    # ask database fo this information from task table
    c.execute("""
    SELECT id, title, created_date, tags, completed
    FROM tasks
    ORDER BY completed, created_date DESC
    """)

    # fetches all cases from database
    rows = c.fetchall()

    # if no task break the function
    if not rows:
        print("No tasks found.")
        return
    # print each task with its state
    for row in rows:
        status = "✓" if row[4] else "✗"

        print(f"[{row[0]}] " f"{row[1]} " f"({row[2]}) " f"[{row[3]}] " f"{status}")


def complete_task():
    """
    change task completion status
    """
    show_tasks()
    print("Enter a task ID to modify task status: ")
    try:
        choice = int(input("> ").strip())
    except ValueError:
        print("Please enter a number.")
        return complete_task()
    c.execute(
        """
              UPDATE tasks
              SET completed = NOT completed
              WHERE id = ?
              """,
        (choice,),
    )
    conn.commit()


def delete_task():
    show_tasks()
    try:
        task_id = int(input("Task ID: "))
    except ValueError:
        print("Please enter a valid task ID.")
        return delete_task()
    c.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

    conn.commit()

    print("Task deleted.")


def search_by_tag():
    tag = input("Tag: ")

    c.execute(
        """
    SELECT *
    FROM tasks
    WHERE tags LIKE ?
    """,
        (f"%{tag}%",),
    )


def main():
    print("Welcome to the RedbooK TodO App!\n")
    while True:
        print("Choose an option:")
        print("1. Add a new task")
        print("2. Mark as completed")
        print("3. Show tasks")
        print("4. Delete a task")
        print("5. Search tasks by tag")
        print("6. Quit\n")
        try:
            choice = int(input("> ").strip())
        except ValueError:
            print("Please enter a number.")
            continue
        if choice not in range(1, 7):
            print("Invalid choice.")
            continue
        elif choice == 1:
            add_task()
        elif choice == 2:
            complete_task()
        elif choice == 3:
            show_tasks()
        elif choice == 4:
            delete_task()
        elif choice == 5:
            search_by_tag()
        elif choice == 6:
            conn.close()
            print("Bye!")
            break


if __name__ == "__main__":
    main()
