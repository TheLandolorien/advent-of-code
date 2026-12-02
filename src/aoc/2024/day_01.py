"""Day 1: Historian Hysteria solution for Advent of Code 2024.

Solves the Historian Hysteria puzzle, which involves analyzing
similiarities between input lists.

Source: https://adventofcode.com/2024/day/1
"""

import typing

from aoc.object_types import Solution

# --- Day 1: Historian Hysteria ---


def sum_distances(left_list: typing.List[int], right_list: typing.List[int]) -> int:
    """Calculate the sum of absolute differences between paired elements.

    Args:
        left_list: A list of integers representing the left column of values.
        right_list: A list of integers representing the right column of values.

    Returns:
        The sum of absolute differences between paired elements after sorting.
    """
    sorted_left = sorted(left_list)
    sorted_right = sorted(right_list)

    total = 0

    for idx, left in enumerate(sorted_left):
        total += abs(left - sorted_right[idx])

    return total


def calculate_similarity_score(left_list: typing.List[int], right_list: typing.List[int]) -> int:
    """Calculate a similarity score based on value frequency.

    Args:
        left_list: A list of integers representing the left column of values.
        right_list: A list of integers representing the right column of values.

    Returns:
        The sum of each value in left_list multiplied by its count in right_list.
    """
    score = 0
    for l in left_list:
        score += l * right_list.count(l)

    return score


def parse_puzzle_input(combined_lists: list[str]) -> tuple[list[int], list[int]]:
    """Parse puzzle input into two lists of integers.

    Args:
        input: A list of strings, each containing two space-separated integers.

    Returns:
        A tuple of two lists: (left_values, right_values) where each list
        contains the parsed integers from the input lines.
    """
    left = []
    right = []

    for line in combined_lists:
        l, r = [int(n) for n in line.split()]
        left.append(l)
        right.append(r)

    return left, right


def solve(puzzle_input: typing.List[str]) -> Solution:
    """Solve the puzzle and return the solution.

    Args:
        puzzle_input: A list of strings containing the puzzle input data.

    Returns:
        A Solution object containing the first and second answers.
    """
    left, right = parse_puzzle_input(combined_lists=puzzle_input)
    return Solution(
        first=sum_distances(left_list=left, right_list=right),
        second=calculate_similarity_score(left_list=left, right_list=right),
    )
