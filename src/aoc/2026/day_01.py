from functools import reduce
import operator
import typing

from aoc.object_types import Solution

# --- Day 1: Dusty Shed ---
# Source: https://adventofcode.com/2026/day/1


def count_occurrences(id_list: list[str]) -> dict[int, int]:
    occurrences = {}

    for identifier in id_list:
        i = int(identifier)
        if i not in occurrences:
            occurrences[i] = 0

        occurrences[i] += 1

    return occurrences


def multiple_top_occurrences(occurrences: dict[int, int], n: int = 3) -> int:
    sorted_occurrences = dict(sorted(occurrences.items(), key=lambda count: count[1], reverse=True))
    return reduce(operator.mul, list(sorted_occurrences.keys())[0:n], 1)


def solve(puzzle_input: typing.List[str]) -> Solution:
    occurrences = count_occurrences(id_list=puzzle_input)
    return Solution(
        first=multiple_top_occurrences(occurrences=occurrences),
        second=None,
    )
