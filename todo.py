import mysql.connector

# Database Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="todo_db"
)

cursor = conn.cursor()

# Add Task
def add_task():
    task = input("Enter Task: ")

    sql = "INSERT INTO tasks(task_name) VALUES(%s)"
    val = (task,)

    cursor.execute(sql, val)
    conn.commit()

    print("Task Added Successfully")


# View Tasks
def view_tasks():

    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()

    print("\n------ TO DO LIST ------")

    for row in rows:
        print(f"ID:{row[0]} | Task:{row[1]} | Status:{row[2]}")

    print("------------------------")


# Update Task
def complete_task():

    task_id = input("Enter Task ID: ")

    sql = "UPDATE tasks SET status='Completed' WHERE id=%s"

    cursor.execute(sql, (task_id,))
    conn.commit()

    print("Task Updated")


# Delete Task
def delete_task():

    task_id = input("Enter Task ID to Delete: ")

    sql = "DELETE FROM tasks WHERE id=%s"

    cursor.execute(sql, (task_id,))
    conn.commit()

    print("Task Deleted")


# Menu
while True:

    print("\n===== TO DO APPLICATION =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == '1':
        add_task()

    elif choice == '2':
        view_tasks()

    elif choice == '3':
        complete_task()

    elif choice == '4':
        delete_task()

    elif choice == '5':
        print("Goodbye!")
        break

    else:
        print("Invalid Choice")

conn.close()