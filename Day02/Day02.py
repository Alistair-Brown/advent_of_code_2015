def day_two(input_lines: list[str]):
    one = 0
    two = 0

    for line in input_lines:
        dimensions = line.split('x')
        result = wrapping_size(int(dimensions[0]), int(dimensions[1]), int(dimensions[2]))
        one += result[0]
        two += result[1]

    print("Day 02: {one}, {two}".format(one = one, two = two))
    

def wrapping_size(width: int, height: int, depth: int) -> (int, int):
    paper: int = 0
    ribbon: int = 0

    paper += 2 * width * height
    smallest_face = width * height
    smallest_peri = 2 * (width + height)

    paper += 2 * width * depth
    if (width * depth) < smallest_face:
        smallest_face = width * depth
    if 2 * (width + depth) < smallest_peri:
        smallest_peri = 2 * (width + depth)


    paper += 2 * height * depth
    if (height * depth) < smallest_face:
        smallest_face = height * depth
    if 2 * (height + depth) < smallest_peri:
        smallest_peri = 2 * (height + depth)

    return paper + smallest_face, (width * height * depth) + smallest_peri
