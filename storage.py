import os
import json
from pathlib import Path

def load_tasks(path):
    if os.path.exists(path):
        try:
            with open(path, encoding='utf-8') as f:
                return json.load(f)
        except json.decoder.JSONDecodeError:
            print(f'Warning: {Path(path).name} is broken, starting fresh.')
            return []
    return []


def save_tasks(path, tasks):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)
    