from itertools import permutations
from pathlib import Path
from utils_anviks import parse_file_content, stopwatch

file = "data.txt"
file0 = "example.txt"
file_path = Path(__file__).parent / file


@stopwatch
def part1():
    barcodes = parse_file_content(file_path, ("\n", ""), str)
    counter = 0

    for barcode in barcodes:
        if "?" in barcode and len(set(barcode)) <= 2:
            counter += 1
        else:
            unique_chars = set(barcode) - {"?"}
            queue = [list(unique_chars)]
            while queue:
                chars = queue.pop(0)
                for perm in permutations(chars):
                    for i, ch in enumerate(barcode):
                        if ch != "?" and ch != perm[i % len(perm)]:
                            break
                    else:
                        counter += len(chars)
                        break
                else:
                    for ch in unique_chars:
                        queue.append(chars + [ch])
                    continue
                break

    return counter


def are_equivalent(a: str, b: str):
    for i in range(min(len(a), len(b))):
        if a[i] != "?" and b[i] != "?" and a[i] != b[i]:
            return False
    return True


@stopwatch
def part2():
    barcode: str = "".join(file_path.read_text().splitlines())

    for i in range(1, len(barcode)):
        for j in range(2, len(barcode) // i):
            if not are_equivalent(
                barcode[(j - 2) * i : (j - 1) * i], barcode[(j - 1) * i : j * i]
            ):
                break
        else:
            return i


if __name__ == "__main__":
    print(part1())  # 7874  | 1.17 seconds
    print(part2())  # 1772  | 0.002 seconds
