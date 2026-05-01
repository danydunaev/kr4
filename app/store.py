from __future__ import annotations

from itertools import count
from threading import Lock


db: dict[int, dict[str, int | str]] = {}
_id_seq = count(start=1)
_id_lock = Lock()

demo_resources: dict[int, dict[str, str]] = {
    1: {"name": "alpha"},
    2: {"name": "beta"},
}


def next_user_id() -> int:
    with _id_lock:
        return next(_id_seq)


def reset_user_store() -> None:
    global _id_seq
    with _id_lock:
        db.clear()
        _id_seq = count(start=1)