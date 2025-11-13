from Day01.Day01 import day_one
from Day02.Day02 import day_two

PUZZLE_SOLVERS = [
    day_one,
    day_two
]

PUZZLE_INPUTS: list[str] = [
    "input_1.txt",
    "input_2.txt",
]

def solve_day(day_num: int) -> None:
    assert day_num > 0, "{day} cannot be a day number, must be a positive integer".format(day = day_num)
    assert day_num <= len(PUZZLE_SOLVERS),  "Do not have a solver for day {day}".format(day = day_num)
    assert day_num <= len(PUZZLE_INPUTS),  "Do not have an input for day {day}".format(day = day_num)

    index: int = day_num - 1
    input_lines = []

    filename: str = PUZZLE_INPUTS[index]
    filepath = "PuzzleInputs/" + filename
    with open(filepath, 'r') as file:
        for line in file:
            input_lines.append(line.strip())

    PUZZLE_SOLVERS[index](input_lines)


if __name__ == '__main__':
    solve_day(1)
    solve_day(2)




