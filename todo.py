import sys
from pathlib import Path
from storage import load_tasks, save_tasks
from tasks import add_task, mark_done, delete_task, format_task, summary

def main():
    DATA = Path(__file__).parent / 'tasks.json'
    usage_line = 'Usage: python3 todo.py add "text" | list | done ID | delete ID'
    if len(sys.argv) < 2:
        print(usage_line)
        return
    
    command = sys.argv[1]
    tasks = load_tasks(DATA)

    if command == 'list':
        for task in tasks:
            print(format_task(task))
        print(summary(tasks))

    elif command == 'add':
        if len(sys.argv) < 3:
            print('Please give the task text.')
            return
        text = sys.argv[2]
        task = add_task(tasks, text)
        save_tasks(DATA, tasks)
        print(f"Added task {task['id']}: {task['text']}")

    elif command == 'done':
        if len(sys.argv) < 3:
            print('Please give a task id.')
            return
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("Task id must be a number.")
            return
        if mark_done(tasks, task_id) is False:
            print(f'No task with id {task_id}.')
            return
        mark_done(tasks, task_id)
        save_tasks(DATA, tasks)
        print(f"Marked task {task_id} as done.")

    elif command == 'delete':
        if len(sys.argv) < 3:
            print('Please give a task id.')
            return
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("Task id must be a number.")
            return
        task = delete_task(tasks, task_id)
        if task is None:
            print(f'No task with id {task_id}.')
            return
        save_tasks(DATA, tasks)
        print(f"Deleted task {task_id}: {task['text']}")
    else:
        print(f"Unknown command: {sys.argv[1]}")
        print(usage_line)
        return

if __name__ == '__main__':
    main()