import hashlib

def day_four(input_lines: list[str]):

    part_one = 0
    part_two = 0
    number = 1
    while True:
        if part_one == 0 and is_advent_coin_one(input_lines[0], number):
            part_one = number

        if part_two == 0 and is_advent_coin_two(input_lines[0], number):
            part_two = number

        if part_one != 0 and part_two != 0:
            break

        number += 1

    print(f"Day 04: {part_one}, {part_two}")

def is_advent_coin_one(input_string: str, number: int):
    string_to_hash = input_string + str(number)
    hashed_val = hashlib.md5(string_to_hash.encode())
    return hashed_val.hexdigest()[:5] == "00000"

def is_advent_coin_two(input_string: str, number: int):
    string_to_hash = input_string + str(number)
    hashed_val = hashlib.md5(string_to_hash.encode())
    return hashed_val.hexdigest()[:6] == "000000"
