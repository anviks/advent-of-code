from collections import Counter
import math
from pathlib import Path
from utils_anviks import parse_file_content, stopwatch

file = "data.txt"
file0 = "example.txt"
file_path = Path(__file__).parent / file
data = parse_file_content(file_path, ("\n",), int)


@stopwatch
def part1():
    return math.prod(map(lambda x: x[0], Counter(data).most_common(3)))


@stopwatch
def part2():
    return math.prod(map(lambda x: x[0], Counter(data).most_common()[-3:]))


if __name__ == "__main__":
    print(part1())
    print(part2())
