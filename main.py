FILE_NAME = "tasks.txt"

def load_tasks():
    try:
        with open(FILE_NAME) as file: 
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError: 
        return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for task in tasks: 
            file.write(task + "\n")

tasks = load_tasks()
while True:
    print("\n1. Add  2. View  3. Complete  4. Delete  5. Exit")
    choice = input("Choose: ")
    if choice == "1": 
        tasks.append("[ ] " + input("Task: ").strip()); save_tasks(tasks)
    elif choice == "2":
        for number, task in enumerate(tasks, 1): 
            print(f"{number}. {task}")
    elif choice == "3":
        try:
            index = int(input("Task number: ")) - 1
            tasks[index] = "[x] " + tasks[index][4:]
            save_tasks(tasks)
        except (ValueError, IndexError):
            print("Invalid number.")
    elif choice == "4":
        try: 
            del tasks[int(input("Task number: ")) - 1]; save_tasks(tasks)
        except (ValueError, IndexError): 
            print("Invalid number.")
    elif choice == "5": 
        break
    else: 
        print("Invalid choice.")
