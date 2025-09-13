def AddTask(tasks):
    task = input("jakie zadanie dodac: ")
    tasks.append(task)

def PrintAllTasks(tasks):
    if not tasks:
        print("brak zadan")
    else:
        for i in range(len(tasks)):
            print(str(i+1) + ": "+ tasks[i])

def DeleteTask(tasks):
    delete = int(input("Numer zadania do usuniecia: ")) - 1
    if 0 <= delete < len(tasks):
        tasks.pop(delete)
    else:
        print("niepoprawny numer zadania")

tasks = []
with open("zadania.txt", "r") as file:
    tasks = file.readlines()
    for i in range(len(tasks)):
        tasks[i] = tasks[i].strip()

print("akcje:")
print("1 - dodaj zadanie")
print("2 - pokaz wszystkie zadania")
print("3 - usun zadanie")
print("0 - wyjscie")
while(True):
    choice = input("wybierz akcje: ")
    match choice:
        case "1":
            AddTask(tasks)
        case "2":
            PrintAllTasks(tasks)
        case "3":
            DeleteTask(tasks)
        case "0":
            break
        case _:
            print("Niepoprawna opcja")

with open("zadania.txt", "w") as file:
    for task in tasks:
        file.write(task + "\n")