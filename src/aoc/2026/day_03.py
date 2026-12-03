"""Day 3: Foggy Forest solution for Advent of Code 2026.

Solves the Foggy Forest puzzle, which counts the number of times that four
trees occur exactly at the four corners of a grid-aligned square to solve
the puzzle of the day.

Source: https://adventofcode.com/2026/day/3
"""

from aoc.object_types import Solution


def count_tree_squares(forest_map: list[str]) -> int:
    """Count trees that form a square on a grid map

    Cycle through all of the combinations of 4 corners of a square
    and count how often each corner contains a tree (marked as #)

    Args:
        forest_map: List of strings denoting a grid of trees (marked as #)
          and spaces (marked as .)

    Returns:
        A integer count of occurrences of 4 trees is a the corner that
            forms a square in the map
    """
    dimension = len(forest_map)
    tree_marker = "#"

    count = 0
    for i in range(dimension):
        for j in range(dimension):
            if forest_map[i][j] != tree_marker:  # top left corner
                continue

            square_size = dimension - max(i, j) - 1
            for k in range(square_size, 0, -1):
                if forest_map[i][j + k] != tree_marker:  # top right corner
                    continue
                if forest_map[i + k][j] != tree_marker:  # bottom left corner
                    continue
                if forest_map[i + k][j + k] != tree_marker:  # bottom right corner
                    continue
                count += 1

    return count


def solve(puzzle_input: list[str]) -> Solution:
    """Orchestrates the puzzle solution and return the answers.

    Args:
        puzzle_input: A list of strings containing the puzzle input data.

    Returns:
        A Solution object containing the Part 1 and Part 2 answers.
    """
    return Solution(
        first=count_tree_squares(forest_map=puzzle_input),
        second=None,
    )
