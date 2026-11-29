tasks = []

def logger(func):
    def wrapper():
        print("Дію виконано!")
        func()
    return wrapper

def task_generator():
    for task in tasks:
        yield task

@logger
def add_task():
    task = input("Введіть завдання: ")
    tasks.append(task)

def show_tasks():
    print("Ваші завдання:")
    for task in task_generator():
        print("-", task)

while True:
    print("\n1. Додати завдання")
    print("2. Показати завдання")
    print("3. Вийти")

    choice = input("Ваш вибір: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        print("До побачення!")
        break
    else:
        print("Невірний вибір!")