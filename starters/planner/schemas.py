from typing import TypedDict

class Task(TypedDict):
    id: str
    task: str
    phase: str
    hours: int
    status: str

class Tasks(TypedDict):
    phase: str
    tasks: list[Task]
    count: int

class Remaining(TypedDict):
    phase: str
    remaining_hours: int

class Progress(TypedDict):
    phase: str
    completed_hours: int
    total_hours: int
    completed_percent: float
