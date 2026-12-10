from pathlib import Path
from utils_anviks import stopwatch

file = "data.txt"
file0 = "example.txt"
file_path = Path(__file__).parent / file


def evaluate_barcode(barcode: str):
    for i in range(1, len(barcode) + 1):
        if all(len({*barcode[j::i], "?"}) <= 2 for j in range(i)):
            return i


@stopwatch
def part1():
    barcodes = file_path.read_text().splitlines()
    counter = 0

    for barcode in barcodes:
        unique_count = len(set(barcode))
        if "?" in barcode and unique_count <= 2:
            counter += 1
            continue

        if num := evaluate_barcode(barcode):
            counter += num

    return counter


@stopwatch
def part2():
    barcode: str = "".join(file_path.read_text().splitlines())
    return evaluate_barcode(barcode)


if __name__ == "__main__":
    print(part1())  # 7874  | 0.005 seconds
    print(part2())  # 1772  | 0.025 seconds
