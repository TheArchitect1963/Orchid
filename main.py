from pathlib import Path
import os
import json

data_file = Path(__file__).parent /'data' / 'tasks.json'
to_do = []
completed = [False] * len(to_do)

data = {
    "to_do": to_do,
    "completed": completed
}

try:
    with open(data_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    to_do = data["to_do"]
    completed = data["completed"]

except FileNotFoundError:
    to_do = []
    completed = []

def save_tasks():
    data = {
        "to_do": to_do,
        "completed": completed
    }

    with open(data_file, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

save_tasks()

while True:
    print('''
░█████╗░██████╗░░█████╗░██╗░░██╗██╗██████╗░
██╔══██╗██╔══██╗██╔══██╗██║░░██║██║██╔══██╗
██║░░██║██████╔╝██║░░╚═╝███████║██║██║░░██║
██║░░██║██╔══██╗██║░░██╗██╔══██║██║██║░░██║
╚█████╔╝██║░░██║╚█████╔╝██║░░██║██║██████╔╝
░╚════╝░╚═╝░░╚═╝░╚════╝░╚═╝░░╚═╝╚═╝╚═════╝░''')

    print('[1] Check to-do list')
    print('[2] Add item')
    print('[3] Remove item')
    print('[4] Mark item as complete')
    print('[5] Clear list')
    print('[6] Exit application')

    choice = int(input('Select the desired operation: '))

    if choice == 1:
        os.system('clear')
        if not to_do:
            print('To-do list is empty')
        else:
            to_do.sort()
            for number, task in enumerate(to_do):
                if completed[number] is True:
                    strikethrough = ''.join(char + '\u0336' for char in task)
                    print(strikethrough)
                else:
                    print(task)
        input('Press Enter to return to the main menu: ')
        continue
    elif choice == 2:
        os.system('clear')
        item = input('Insert item to be added to the list: ')
        to_do.append(item)
        completed.append(False)
        save_tasks()
        continue
    elif choice == 3:
        os.system('clear')
        delete_me = input('Write the item you want to remove: ')

        if delete_me in to_do:
            index = to_do.index(delete_me)
            to_do.pop(index)
            completed.pop(index)
            save_tasks()
        else:
            print('Item not found.')
            continue
    elif choice == 4:
        os.system('clear')
        for number, task in enumerate(to_do):
            print(number, task)
        selection = int(input('Select the task you want to mark as completed from the numbers above: '))
        chosen = to_do[selection]
        completed[selection] = not completed[selection]
        save_tasks()
        strikethrough = ''.join(char + '\u0336' for char in chosen)
        continue
    elif choice == 5:
        os.system('clear')
        erase_list = input('Are you sure you want to erase all items in the list? (yes/no): ' )
        if erase_list == 'yes':
            to_do.clear()
            completed.clear()
            save_tasks()

            input('List erased. Press Enter to return to the main menu: ')
        elif erase_list == 'no':
            input('List not erased. Press Enter to return to the main menu: ')
            continue
    elif choice == 6:
        break
    else:
        os.system('clear')
        input('Unrecognised input, select an option from 1-6. Press Enter to return to the main menu: ')