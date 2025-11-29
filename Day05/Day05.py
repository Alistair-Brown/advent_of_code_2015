NAUGHTY_STRINGS: list[str] = ["ab", "cd", "pq", "xy"]
VOWELS: list[str] = ["a", "e", "i", "o", "u"]

def day_five(input_lines: list[str]):
    part_one = sum([1 if string_is_nice_one(line) else 0 for line in input_lines])
    part_two = sum([1 if string_is_nice_two(line) else 0 for line in input_lines])

    print(f"Day 05: {part_one}, {part_two}")

def string_is_nice_one(string: str) -> bool:
    have_double: bool = False
    num_vowels: int = 0

    for index in range(len(string)):
        if (num_vowels < 3) and (string[index] in VOWELS):
            num_vowels += 1
        if (have_double == False) and (index < len(string) - 1) and (string[index] == string[index + 1]):
            have_double = True
        if index < len(string) - 1:
            test_string = string[index] + string[index + 1]
            if test_string in NAUGHTY_STRINGS:
                return False

    return have_double and (num_vowels >= 3)

def string_is_nice_two(string: str) -> bool:
    have_sandwich: bool = False
    have_repeating_pair: bool = False
    previous_pairs: list[str] = []

    for index in range(len(string)):
        if (have_sandwich == False) and (index < len(string) - 2):
            have_sandwich = string[index] == string[index + 2]
        if (have_repeating_pair == False) and (index < len(string) - 1):
            test_string = string[index] + string[index + 1]
            have_repeating_pair = test_string in previous_pairs
        if index > 0:
            pair = string[index - 1] + string[index]
            previous_pairs.append(pair)

    return have_sandwich and have_repeating_pair