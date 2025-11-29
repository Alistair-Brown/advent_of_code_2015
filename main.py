from pathlib import Path
from Day01.Day01 import day_one
from Day02.Day02 import day_two
from Day03.Day03 import day_three
from Day04.Day04 import day_four
from Day05.Day05 import day_five

PUZZLE_SOLVERS = [
    day_one,
    day_two,
    day_three,
    day_four,
    day_five
]

PUZZLE_INPUTS: list[str] = [
    "input_1.txt",
    "input_2.txt",
    "input_3.txt",
    "input_4.txt",
    "input_5.txt"
]

def solve_day(day_num: int) -> None:
    assert day_num > 0, "{day} cannot be a day number, must be a positive integer".format(day = day_num)
    assert day_num <= len(PUZZLE_SOLVERS),  "Do not have a solver for day {day}".format(day = day_num)
    assert day_num <= len(PUZZLE_INPUTS),  "Do not have an input for day {day}".format(day = day_num)

    index: int = day_num - 1

    filename: str = PUZZLE_INPUTS[index]
    filepath = Path("PuzzleInputs/" + filename)
    input_lines = filepath.read_text(encoding = "utf-8").splitlines()

    PUZZLE_SOLVERS[index](input_lines)


if __name__ == '__main__':

    for x in range(1, len(PUZZLE_SOLVERS) + 1):
        if x == 4:
            print("Day 4 is too slow")
        else:
            solve_day(x)





