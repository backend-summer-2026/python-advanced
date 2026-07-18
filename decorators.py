from typing import Any, Callable
from time import time


def timer(func: Callable) -> Callable[[], None]:

    def wrapper() -> None:
        start_time = time()
        func()
        end_time = time()

        print(f"timer: {end_time - start_time}")

    return wrapper


def is_json(func: Callable) -> Callable[[str], str]:

    def wrapper(file_path: str) -> Any:
        if file_path.endswith(".json"):
            return func(file_path)
        raise ValueError(f"{file_path} is not json file.")

    return wrapper
