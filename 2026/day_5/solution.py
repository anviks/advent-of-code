from itertools import product
from pathlib import Path
from utils_anviks import stopwatch

file = "data.txt"
file0 = "example.txt"
file_path = Path(__file__).parent / file
data = file_path.read_text().replace("[", "").replace("]", "").split()


def apply_button(val: int, button: str):
    if button[0] == "*":
        result = val * int(button[1:])
    elif button[0] == "/":
        result = val // int(button[1:])
    elif "->" in button:
        old, _, new = button.partition("->")
        result = int(str(val).replace(old, new))
    elif button == "oct":
        result = int(oct(val)[2:])
    elif button == "bksp":
        result = int(str(val)[:-1] or "0")
    else:
        result = int(str(val) + button)

    if result >= 10000:
        return val
    return result


@stopwatch
def part1():
    sequences = []
    for i in range(1, 4):
        sequences.extend(list(product(data, repeat=i)))

    results = set()
    for seq in sequences:
        num = 0
        for button in seq:
            num = apply_button(num, button)
        results.add(num)

    return sum(results)


@stopwatch
def part2():
    seen = {0}
    while True:
        size = len(seen)
        for button in data:
            for num in seen.copy():
                seen.add(apply_button(num, button))
        if len(seen) == size:
            return sum(seen)


if __name__ == "__main__":
    print(part1())  # 24710     | 0.0008 seconds
    print(part2())  # 41211994  | 0.11 seconds
