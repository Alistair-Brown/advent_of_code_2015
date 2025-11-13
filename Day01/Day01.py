def day_one(input_lines : list[str]):
    floor = 0
    basement_instruction = 0

    instruction_pos = 0
    for char in input_lines[0]:
        instruction_pos += 1

        if char == '(':
            floor += 1
        elif char == ')':
            floor -= 1
        else:
            assert False, "Unexpected character {char}".format(char = char)

        if floor < 0 and basement_instruction == 0:
            basement_instruction = instruction_pos

    print("Day 01: {one}, {two}".format(one = floor, two = basement_instruction))

