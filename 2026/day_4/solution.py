from itertools import permutations
from pathlib import Path
from utils_anviks import parse_file_content, stopwatch

file = "data.txt"
file0 = "example.txt"
file_path = Path(__file__).parent / file
data = parse_file_content(file_path, ("\n", ""), str)
colours = {"r", "o", "y", "g", "b", "v"}


@stopwatch
def part1():
    counter = 0

    for barcode in data:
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


@stopwatch
def part2():
    barcode = "".join(parse_file_content(file_path, ("\n",), str))
    counter = 0

    # unique_chars = set(barcode) - {"?"}
    # queue = [list(unique_chars)]
    # while queue:
    #     chars = queue.pop(0)
    #     print(len(chars))
    #     for perm in permutations(chars):
    #         for i, ch in enumerate(barcode):
    #             if ch != "?" and ch != perm[i % len(perm)]:
    #                 break
    #         else:
    #             counter += len(chars)
    #             break
    #     else:
    #         for ch in unique_chars:
    #             queue.append(chars + [ch])
    #         continue
    #     break

    return counter


if __name__ == "__main__":
    print(part1())  # 7874  | 1.17 seconds
    print(part2())
