from __future__ import annotations

from functools import partial
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from typing import Any, Callable

DATA_DIR = Path(__file__).parent.parent / "data"


def get_data(name: str, cast: Callable = lambda x: x) -> Any:
    file_path = DATA_DIR / name

    if not file_path.exists():
        raise FileNotFoundError(f"File {file_path} does not exist")

    data = file_path.read_text()
    try:
        return cast(data)
    except Exception as e:
        raise ValueError(f"Failed to cast data from '{name}' as '{cast}'") from e


def newline_separated_list(input_str: str, cast_values: Callable = lambda x: x) -> list:
    return [cast_values(val) for val in input_str.split("\n")]


newline_separated_list_int = partial(newline_separated_list, cast_values=int)
