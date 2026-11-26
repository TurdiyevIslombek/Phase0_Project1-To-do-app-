# To-do app

This app let's you to add your tasks, marks them as done, show list of tasks, and delete them. Tasks are saved in `tasks.json`.

## Setup
```
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Usage
```
$ python3 todo.py add "text"
Added task 1: text
$ python3 todo.py list
1. [ ] text
0 of 1 tasks done.
$ python3 todo.py done 1
Marked task 1 as done.
$ python3 todo.py delete 1
Deleted task 1: text.

```

## Tests
```
$ python3 -m pytest -v
============================================= test session starts =============================================
============================================= 18 passed in 0.03s ==============================================
```