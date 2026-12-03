import pytest


@pytest.mark.parametrize(
    "example_number,example_solutions",
    [
        (1, (1, None)),
        (2, (1, None)),
        (3, (1, None)),
        (4, (1, None)),
        (5, (2, None)),
        (6, (2, None)),
        (7, (2, None)),
        (8, (2, None)),
        (9, (5, None)),
        (10, (30, None)),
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

    assert (
        first == mock_first
    ), "should count the number of times that four trees occur exactly at the four corners of a grid-aligned square"
    assert second == mock_second, "should <PART_2_SCENARIO>"
