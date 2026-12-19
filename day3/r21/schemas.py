"""Explicit output contracts for structured MCP tool results."""
from typing import TypedDict

class Record(TypedDict):
    id: int
    group: str
    pre_test: int
    post_test: int
    gain: int

class GroupData(TypedDict):
    group: str
    count: int
    records: list[Record]

class LearningGain(TypedDict):
    group: str
    count: int
    mean_pre_test: float
    mean_post_test: float
    total_gain: int
    mean_gain: float
    unit: str

class GroupComparison(TypedDict):
    group_a: str
    group_b: str
    mean_gain_a: float
    mean_gain_b: float
    difference: float
    unit: str
    interpretation: str
