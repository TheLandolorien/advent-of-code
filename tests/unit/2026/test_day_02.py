import pytest


@pytest.mark.parametrize(
    "example_number,example_solutions",
    [
        (1, (16, 25)),
        (2, (11, 31)),
        (3, (30, 31)),
        (4, (35, 35)),
        (5, (16, 32)),
        (6, (21, 33)),
        (7, (37, 55)),
        (8, (23, 103)),
    ],
)
def test_solve_calculates_puzzle_answers(
    example_number,
    example_solutions,
    puzzle_module,
    mock_puzzle_inputs,
):
    mock_puzzle_input = mock_puzzle_inputs[example_number - 1]
    mock_first, mock_second = example_solutions

    first, second = puzzle_module.solve(puzzle_input=mock_puzzle_input)

    assert first == mock_first, "should calculate total distance traveled"
    assert second == mock_second, "should calculate furthest possible distance traveled"


@pytest.mark.parametrize(
    "original,rearranged",
    [
        ("rybryb", "rrbbyy"),
        ("vrvbvg", "rvvvbg"),
        ("groovyyoyo", "rvgyyyoooo"),
        ("roygbvroygbvroygbv", "rrrvvvbbbgggyyyooo"),
    ],
)
def test_rearrange_program(original, rearranged, puzzle_module):
    result = puzzle_module.rearrange_program(program=original)

    assert result == rearranged, "should rearrange program for furthest distance"
