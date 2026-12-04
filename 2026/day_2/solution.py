from collections import Counter
from pathlib import Path
from utils_anviks import parse_file_content, stopwatch

file = "data.txt"
file0 = "example.txt"
file_path = Path(__file__).parent / file
data = parse_file_content(file_path, ("",), str)
pattern = ["r", "o", "y", "g", "b", "v"]


def walk(program: list[str]) -> int:
    pos = walked = 0

    for c in program:
        new_pos = pattern.index(c)
        walked += ((new_pos - pos) % 6) or 6
        pos = new_pos

    return walked


@stopwatch
def part1():
    return walk(data)


@stopwatch
def part2():
    counter = Counter(data)
    stuff = sorted(counter.items(), key=lambda item: pattern.index(item[0]))[::-1]

    max_walked = 0
    for i in range(len(stuff)):
        max_walked = max(
            max_walked, walk(list("".join([c * n for c, n in stuff[i:] + stuff[:i]])))
        )

    return max_walked


if __name__ == "__main__":
    print(part1())  # 3645  | 0.00012 seconds
    print(part2())  # 5887  | 0.0006 seconds
