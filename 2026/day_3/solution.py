from pathlib import Path
from utils_anviks import Cell, parse_file_content, stopwatch, Grid

file = "data.txt"
file0 = "example.txt"
file_path = Path(__file__).parent / file
data = parse_file_content(file_path, ("\n", ""), str)


@stopwatch
def part1():
    grid = Grid(data)
    squares = 0

    for cell_1 in grid.find("#"):
        for i, slot_2 in enumerate(grid.rows[cell_1.row][cell_1.column + 1 :], start=1):
            if (
                slot_2 == "#"
                and grid.get((cell_1.row + i, cell_1.column)) == "#"
                and grid.get((cell_1.row + i, cell_1.column + i)) == "#"
            ):
                squares += 1

    return squares


@stopwatch
def part2():
    grid = Grid(data)
    cells = {cell for cell, val in grid.items() if val == "#"}
    squares = 0

    for cell_1 in cells:
        for i in range(cell_1.row, grid.height):
            # Start from col+1 to avoid redundantly checking both 0 and 90 degree rotations
            for j in range(cell_1.column + 1, grid.width):
                cell_2 = Cell(i, j)
                diff = cell_2 - cell_1
                cell_3 = cell_1 + diff.rotated_right
                cell_4 = cell_3 + diff

                if cell_2 in cells and cell_3 in cells and cell_4 in cells:
                    squares += 1

    return squares


if __name__ == "__main__":
    print(part1())  # 322   | 0.059 seconds
    print(part2())  # 1281  | 1.71 seconds
