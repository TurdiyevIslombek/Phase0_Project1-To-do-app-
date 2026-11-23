import pytest
from storage import load_tasks, save_tasks

def test_load_missing(tmp_path):
    path = tmp_path / 'nope.json'
    tasks = load_tasks(path)
    assert tasks == []

def test_save_then_load(tmp_path):
    path = tmp_path / 't.json'
    tasks = [{"id": 1, "text": "buy bread", "done": False}]
    save_tasks(path, tasks)
    loaded_tasks = load_tasks(path)
    assert loaded_tasks == tasks

def test_load_broken(tmp_path):
    path = tmp_path / 'bad.json'
    with open(path, 'w', encoding='utf-8') as f:
        f.write('oops')
    assert load_tasks(path) == []
