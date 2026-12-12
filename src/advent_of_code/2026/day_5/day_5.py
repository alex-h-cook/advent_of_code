from pathlib import Path
from typing import Callable

"""
with open(Path(__file__).parent / "input.txt") as f:
    buttons_str: list[str] = f.readline().rstrip("\n").split(" ")
    #BUTTONS = parse_buttons(buttons_str)
    print(buttons_str)
"""

DISPLAY_LENGTH = 4

def bksp(x: int) -> int:
    result_str = str(x)
    if len(result_str) < 2:
        return 0
    result = int(result_str[:-1])
    return result

def append(x: int, A: int) -> int:
    s = str(x) + str(A)
    if len(s) > DISPLAY_LENGTH:
        return x
    return int(s)

def octal(x: int) -> int:
    s = str(x)
    n = len(s)
    result_str = ""
    highest_power = 0
    while 8**highest_power <= x:
        highest_power += 1
    for power in reversed(range(highest_power)):
        result_str += str(x // (8**power))
        x -= (x // 8**power) * 8**power
    if result_str == "":
        result_str = "0"
    if len(result_str) > DISPLAY_LENGTH:
        return x
    result = int(result_str)
    return int(result)

def mult(x: int, A: int) -> int:
    result = x * A
    result_str = str(result)
    if len(result_str) > DISPLAY_LENGTH:
        return x
    return result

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
        seen: dict[int, int], #value, curr_presses when found
        buttons: dict[Callable, list[int]],
        max_presses: int | None = None,
        curr_presses: int = 0,
        ) -> set[int]:
    if x in seen and seen[x] <= curr_presses:
        return # Stop exploring, we can't get to any new numbers
    seen[x] = curr_presses
    if max_presses and curr_presses == max_presses:
        return
    if max_presses and curr_presses > max_presses:
        raise ValueError(f"Max button presses exceeded")
    for button, args in buttons:
        #print(f"{' '*(curr_presses)}{button(x, *args)}: {button.__name__} {args if args else ""}")
        permute_button_presses(
            x=button(x, *args),
            seen=seen,
            buttons=buttons,
            max_presses=max_presses,
            curr_presses=curr_presses+1,
        )
    return


def solution_part_1(x: int=0) -> int:
    seen = {}
    permute_button_presses(0, seen, BUTTONS, 3) 
    #print(sorted(seen.keys()))
    return sum(seen.keys())

def solution_part_2(x: int=0, batch_depth: int=100) -> int:
    """
    this fails because the call stack limit is exceeded
    we need to find a way to limit the number of recursive calls
    
    My solution:
    permute button presses in batches
    My solution is not perfect, it relies on the assumption that we can pick a
    batch depth large enough that we can find new numbers within a finite number
    of button presses, limited by the python call stack limit.
    """

    batch_depth
    len_prev_seen = -1
    seen = {}
    while len(seen) != len_prev_seen:
        len_prev_seen = len(seen)
        permute_button_presses(
            x=0,
            seen=seen,
            buttons=BUTTONS,
            max_presses=batch_depth,
            curr_presses=0
            )
    return sum(seen.keys())


print(solution_part_1())
print(solution_part_2())