import sys
import json
from pathlib import Path
from storage import load_tasks, save_tasks
from tasks import next_id, add_task, find_task, mark_done, delete_task, format_task, summary
DATA = Path(__file__).parent / 'tasks.json'


command = sys.argv[1]
tasks = load_tasks(DATA)

if command == 'list':
    for task in tasks:
        print(format_task(task))
    print(summary(tasks))

elif command == 'add':
    text = sys.argv[2]
    add_task(tasks, text)
    save_tasks(DATA, tasks)
    print(f"Added task {tasks[-1]['id']}: {text}")

elif command == 'done':
    task_id = int(sys.argv[2])
    mark_done(tasks, task_id)
    save_tasks(DATA, tasks)
    print(f"Marked task {task_id} as done.")

elif command == 'delete':
    task_id = int(sys.argv[2])
    task_text = find_task(tasks, task_id)['text']
    delete_task(tasks, task_id)
    save_tasks(DATA, tasks)
    print(f"Deleted task {task_id}: {task_text}")