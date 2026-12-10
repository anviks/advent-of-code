from itertools import zip_longest
from pathlib import Path
from utils_anviks import stopwatch

file = "data.txt"
file0 = "example.txt"
file_path = Path(__file__).parent / file


@stopwatch
def part1():
    barcodes = file_path.read_text().splitlines()
    counter = 0

    for barcode in barcodes:
        unique_count = len(set(barcode))
        if "?" in barcode and unique_count <= 2:
            counter += 1
            continue

        for i in range(1, len(barcode) + 1):
            stuff = [barcode[j : j + i :] for j in range(0, len(barcode), i)]
            if all(
                len(set(x) - {"?"}) <= 1 for x in zip_longest(*stuff, fillvalue="?")
            ):
                counter += i
                break

    return counter


@stopwatch
def part2():
    barcode: str = "".join(file_path.read_text().splitlines())

    for i in range(1, len(barcode) + 1):
        stuff = [barcode[j : j + i :] for j in range(0, len(barcode), i)]
        if all(len(set(x) - {"?"}) <= 1 for x in zip_longest(*stuff, fillvalue="?")):
            return i


if __name__ == "__main__":
    print(part1())  # 7874  | 0.008 seconds
    print(part2())  # 1772  | 0.03 seconds
