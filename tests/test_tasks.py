from tasks import next_id, add_task, find_task, mark_done, delete_task, format_task, summary

def test_next_id():
    assert next_id([]) == 1
    tasks = []
    add_task(tasks, 'buy bread')
    add_task(tasks, 'call to mom')
    delete_task(tasks, 1)
    assert next_id(tasks) == 3    

def test_add_task():
    tasks = []
    assert add_task(tasks, 'buy bread') == {'id': 1, 'text': 'buy bread', 'done': False}
    assert len(tasks) == 1

def test_find_missing_task():
    assert find_task([], 1) is None

def test_mark_done_existing():
    tasks = [{'id': 1, 'text': 'buy bread', 'done': False}, 
             {'id': 2, 'text': 'Cook', 'done': False}]
    assert mark_done(tasks, 1)
    
def test_mark_done_missing():
    tasks = [{'id': 1, 'text': 'buy bread', 'done': False}, 
    {'id': 2, 'text': 'Cook', 'done': False}]
    assert mark_done(tasks, 3) == False

def test_delete():
    tasks = [{'id': 1, 'text': 'buy bread', 'done': False}, 
    {'id': 2, 'text': 'Cook', 'done': False}]
    assert delete_task(tasks, 1) == {'id': 1, 'text': 'buy bread', 'done': False}
    assert len(tasks) == 1
    assert delete_task(tasks, 3) is None


def test_format_task_done():
    task = {'id': 1, 'text': 'Cook', 'done': True}
    assert format_task(task) == '1. [x] Cook'

def test_format_task_not_done():
    task = {'id': 1, 'text': 'Cook', 'done': False}
    assert format_task(task) == '1. [ ] Cook'

def test_summary_with_tasks():
    tasks = [{'id': 1, 'text': 'buy bread', 'done': False}, 
             {'id': 2, 'text': 'Cook', 'done': False}]
    mark_done(tasks, 2)
    assert summary(tasks) == '1 of 2 tasks done.'
    assert summary([]) == 'No tasks yet.'

def test_summary_without_tasks():
    tasks = []
    assert summary(tasks) == 'No tasks yet.'

def test_delete_returns_task():
    tasks = [{'id': 1, 'text': 'buy bread', 'done': False}, 
             {'id': 2, 'text': 'Cook', 'done': False}]
    assert delete_task(tasks, 1) == {'id': 1, 'text': 'buy bread', 'done': False}
    assert len(tasks) == 1
    assert find_task(tasks, 1) is None

def test_delete_after_gap():
    tasks = [{'id': 2, 'text': 'buy bread', 'done': False}, 
             {'id': 3, 'text': 'Cook', 'done': False}]
    assert delete_task(tasks, 3) == {'id': 3, 'text': 'Cook', 'done': False}
    assert find_task(tasks, 2) == {'id': 2, 'text': 'buy bread', 'done': False}


def test_delete_missing():
    tasks = [{'id': 1, 'text': 'buy bread', 'done': False}]
    assert delete_task(tasks, 9) is None
    assert len(tasks) == 1

def test_mark_done_sets_flag():
    tasks = [{'id': 1, 'text': 'buy bread', 'done': False}]
    mark_done(tasks, 1)
    assert tasks[0]['done'] is True

def test_find_existing():
    tasks = [{'id': 1, 'text': 'buy bread', 'done': False}, 
             {'id': 2, 'text': 'Cook', 'done': False}]
    assert find_task(tasks, 2)['text'] == 'Cook'