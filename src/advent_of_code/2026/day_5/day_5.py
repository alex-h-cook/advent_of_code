from pathlib import Path
from typing import Callable

"""
with open(Path(__file__).parent / "input.txt") as f:
    buttons_str: list[str] = f.readline().rstrip("\n").split(" ")
    #BUTTONS = parse_buttons(buttons_str)
    print(buttons_str)
"""


def bksp(x: int) -> int:
    s = str(x)
    if len(s) < 2:
        return 0
    return int(s[:-1])

def append(x: int, A: int) -> int:
    return int(str(x) + str(A))

def octal(x: int) -> int:
    s = str(x)
    n = len(s)
    result = ""
    highest_power = 0
    while 8**highest_power <= x:
        highest_power += 1
    for power in reversed(range(highest_power)):
        result += str(x // (8**power))
        x -= (x // 8**power) * 8**power
    if result == "":
        result = "0"
    return int(result)

def mult(x: int, A: int) -> int:
    return x * A

def div(x: int, A: int) -> int:
    return x // A

def replace(x: int, A: int, B: int) -> int:
    s, a, b = str(x), str(A), str(B)
    return int(s.replace(a, b))

BUTTONS: list[tuple[Callable, list[int]]] = [
    (bksp, []),
    (append, [9]),
    (octal, []),
    (mult, [6]),
    (append, [8]),
    (div, [2]),
    (mult, [7]),
    (replace, [1, 9]),
    (replace, [0, 5]),
]

EXAMPLE_BUTTONS = [
    (append, [9]),
    (mult, [9]),
    (div, [2]),
    (replace, [1, 9]),
    (octal, []),
    (bksp, []),
]


def permute_button_presses(
        x: int,
        remaining_presses: int,
        seen: dict[int, int], #value, remaining_presses
        buttons: dict[Callable, list[int]],
        ) -> set[int]:
    if x in seen and seen[x] >= remaining_presses:
        return # Stop exploring, we can't get to any new numbers
    seen[x] = remaining_presses
    if remaining_presses == 0:
        return
    if remaining_presses < 0:
        raise ValueError(f"Remaining presses {remaining_presses} < 0")
    for button, args in buttons:
        print(f"{' '*(3-remaining_presses)}{button(x, *args)}: {button.__name__} {args if args else ""}")
        permute_button_presses(
            x=button(x, *args),
            remaining_presses=remaining_presses-1,
            seen=seen,
            buttons=buttons,
        )
    return


def solution_part_1(x:int=0) -> int:
    seen = {}
    permute_button_presses(0, 3, seen, BUTTONS) 
    print(sorted(seen.keys()))
    return sum(seen.keys())


print(solution_part_1())