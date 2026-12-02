"""Day 2: Fulminating Farmland solution for Advent of Code 2026.

Solves the Fulminating Farmland puzzle, which calculates the total
distance a robot travels when following their program.

Source: https://adventofcode.com/2026/day/2
"""

from aoc.object_types import Solution


def calculate_total_distance(program: str) -> int:
    """Calculate the total distance based on the program.

    Args:
        program: A string representing the program to process.

    Returns:
        The calculated total distance as an integer.
    """
    waypoint_loop = "roygbv"
    series = waypoint_loop[:]

    position = 0
    for waypoint in program:
        if waypoint not in series[position + 1 :]:
            series += waypoint_loop
        position += series[position + 1 :].index(waypoint) + 1

    return position


def solve(puzzle_input: list[str]) -> Solution:
    """Orchestrates the puzzle solution and return the answers.

    Args:
        puzzle_input: A list of strings containing the puzzle input data.

    Returns:
        A Solution object containing the Part 1 and Part 2 answers.
    """
    return Solution(
        first=calculate_total_distance(program=puzzle_input[0]),
        second=None,
    )
