def next_id(tasks):
    n_id = 0
    for task in tasks:
        if task['id'] > n_id:
            n_id = task['id']        
    return n_id + 1


def add_task(tasks, text):
    n_id = next_id(tasks)
    task = {'id': n_id, 'text': text, 'done': False}
    tasks.append(task)
    return task

def find_task(tasks, task_id):
    for task in tasks:
        if task['id'] == task_id:
            return task
    return None

def mark_done(tasks, task_id):
    task = find_task(tasks, task_id)
    if task == None:
        return False
    task['done'] = True
    return True


def delete_task(tasks, task_id):
    task = find_task(tasks, task_id)
    if task == None:
        return None
    tasks.remove(task)
    return tasks

def format_task(task):
    if task['done']:
        return f"{task['id']}. [x] {task['text']}"
    return f"{task['id']}. [ ] {task['text']}"


def summary(tasks):
    if len(tasks) == 0:
        return "No tasks yet."
    done = 0
    for task in tasks:
        if task['done']:
            done += 1
    return f'{done} of {len(tasks)} tasks done.'
