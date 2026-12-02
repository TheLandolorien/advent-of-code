"""Day 2: Fulminating Farmland solution for Advent of Code 2026.

Solves the Fulminating Farmland puzzle, which calculates the total
distance a robot travels when following their program.

Source: https://adventofcode.com/2026/day/2
"""

from aoc.object_types import Solution


def calculate_total_distance(program: str) -> int:
    """Calculate the total distance based on the program.

    Args:
        program: A string representing the robot's program to follow.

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


def rearrange_program(program: str) -> str:
    """Rearrange the program according to the waypoint rules.

    Args:
        program: A string representing the program to rearrange.

    Returns:
        The rearranged program as a string.
    """
    current_waypoint = "r"
    remaining_waypoint_options = "roygbv"
    new_program = ""
    remaining_program = program[:]

    while remaining_program:
        new_program += current_waypoint * remaining_program.count(current_waypoint)
        remaining_program = "".join([s for s in remaining_program if s != current_waypoint])
        remaining_waypoint_options = remaining_waypoint_options.replace(current_waypoint, "")

        found = False
        for waypoint_option in reversed(remaining_waypoint_options):
            if not found and waypoint_option in remaining_program:
                current_waypoint = waypoint_option
                found = True
            if found:
                continue

    return new_program


def solve(puzzle_input: list[str]) -> Solution:
    """Orchestrates the puzzle solution and return the answers.

    Args:
        puzzle_input: A list of strings containing the puzzle input data.

    Returns:
        A Solution object containing the Part 1 and Part 2 answers.
    """

    return Solution(
        first=calculate_total_distance(program=puzzle_input[0]),
        second=calculate_total_distance(program=rearrange_program(program=puzzle_input[0])),
    )
