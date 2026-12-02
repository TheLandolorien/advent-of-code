"""Day 1: Dusty Shed solution for Advent of Code 2026.

This module provides functions to solve the Dusty Shed puzzle, which involves
analyzing identifier occurrences and finding extreme values based on frequency.

Source: https://adventofcode.com/2026/day/1
"""

from functools import reduce
import operator
import typing

from aoc.object_types import Solution


def count_occurrences(id_list: list[str]) -> dict[int, int]:
    """Count occurrences of each identifier in the input list.

    Args:
        id_list: A list of string identifiers to count.

    Returns:
        A dictionary mapping integer identifiers to their occurrence counts.
    """
    occurrences = {}

    for identifier in id_list:
        i = int(identifier)
        if i not in occurrences:
            occurrences[i] = 0

        occurrences[i] += 1

    return occurrences


def multiple_extreme_occurrences(
    occurrences: dict[int, int],
    n: int = 3,
    most_common: bool = True,
) -> int:
    sorted_occurrences = dict(
        sorted(occurrences.items(), key=lambda count: count[1], reverse=most_common)
    )
    return reduce(operator.mul, list(sorted_occurrences.keys())[0:n], 1)


def solve(puzzle_input: typing.List[str]) -> Solution:
    """Calculate the product of the n most extreme identifiers.

    Args:
        occurrences: A dictionary mapping identifiers to their occurrence counts.
        n: The number of extreme occurrences to consider (default: 3).
        most_common: If True, find the n most common identifiers. If False,
            find the n least common identifiers (default: True).

    Returns:
        The product of the n extreme identifiers.
    """
    occurrences = count_occurrences(id_list=puzzle_input)
    return Solution(
        first=multiple_extreme_occurrences(occurrences=occurrences),
        second=multiple_extreme_occurrences(occurrences=occurrences, most_common=False),
    )
