from typing import TypedDict

class Reference(TypedDict):
    id: str
    title: str
    year: int
    topic: str
    method: str

class Selection(TypedDict):
    ids: list[str]
    count: int

class MethodCounts(TypedDict):
    topic: str
    counts: dict[str, int]
