from dataclasses import dataclass

def day_three(input_lines: list[str]):

    part_one_current_pos = PresentPosition(0,0)

    # For part two we have a current position for the character we're currently considering, and then another value
    # representing the last position of the other character. After each step we swap the buffers.
    part_two_current_pos = PresentPosition(0,0)
    part_two_other_pos = PresentPosition(0,0)
    part_one_positions = { part_one_current_pos }
    part_two_positions = { part_two_current_pos }

    for instruction in input_lines[0]:
        if instruction == '^':
            part_one_current_pos = PresentPosition(part_one_current_pos.x, part_one_current_pos.y + 1)
            part_two_current_pos = PresentPosition(part_two_current_pos.x, part_two_current_pos.y + 1)
        elif instruction == 'v':
            part_one_current_pos = PresentPosition(part_one_current_pos.x, part_one_current_pos.y - 1)
            part_two_current_pos = PresentPosition(part_two_current_pos.x, part_two_current_pos.y - 1)
        elif instruction == '>':
            part_one_current_pos = PresentPosition(part_one_current_pos.x + 1, part_one_current_pos.y)
            part_two_current_pos = PresentPosition(part_two_current_pos.x + 1, part_two_current_pos.y)
        elif instruction == '<':
            part_one_current_pos = PresentPosition(part_one_current_pos.x - 1, part_one_current_pos.y)
            part_two_current_pos = PresentPosition(part_two_current_pos.x - 1, part_two_current_pos.y)
        else:
            assert False, "Invalid present instruction"

        part_one_positions.add(part_one_current_pos)
        part_two_positions.add(part_two_current_pos)

        # Swap the part two buffers
        swap_pos = part_two_current_pos
        part_two_current_pos = part_two_other_pos
        part_two_other_pos = swap_pos

    print(f"Day 03: {len(part_one_positions)}, {len(part_two_positions)}")

@dataclass(frozen=True)
class PresentPosition:
    x : int
    y : int