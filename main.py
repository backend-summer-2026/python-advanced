import json
from decorators import timer, is_json
from typing import Any


@timer
def get_result() -> None:
    result = 0
    for i in range(1_000_000):
        result += i

    print(result)


@is_json
def read_json(file_path: str) -> Any:
    with open(file_path) as f:
        data = json.load(f)
    return data


data = read_json('data.json')
print(data)

