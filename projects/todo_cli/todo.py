import json
import sys
from pathlib import Path

data_file = Path('todo.json')

def load_tasks():
    if data_file.exists():
        with open(data_file) as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    with open(data_file, 'w') as f:
        json.dump(tasks, f, indent=2)


def add(task):
    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added: {task}")


def list_tasks():
    tasks = load_tasks()
    for i, t in enumerate(tasks, 1):
        print(f"{i}. {t}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python todo.py [add/list] [task]")
        return
    cmd = sys.argv[1]
    if cmd == 'add' and len(sys.argv) > 2:
        add(' '.join(sys.argv[2:]))
    elif cmd == 'list':
        list_tasks()
    else:
        print("Invalid command")


if __name__ == '__main__':
    main()
