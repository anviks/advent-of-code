from pathlib import Path
from utils_anviks import parse_file_content, stopwatch, Grid

file = "data.txt"
file0 = "example.txt"
file_path = Path(__file__).parent / file
data = parse_file_content(file_path, ("\n", ""), str)


@stopwatch
def part1():
    grid = Grid(data)
    squares = 0

    for cell_1 in grid.find("#"):
        for i, cell_2 in enumerate(grid.rows[cell_1.row][cell_1.column + 1 :], start=1):
            if (
                cell_2 == "#"
                and grid.get((cell_1.row + i, cell_1.column)) == "#"
                and grid.get((cell_1.row + i, cell_1.column + i)) == "#"
            ):
                squares += 1

    return squares


@stopwatch
def part2():
    pass


if __name__ == "__main__":
    print(part1())  # 322 | 0.008 seconds
    print(part2())
