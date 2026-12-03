from collections import defaultdict

with open("./day_2_input.txt") as f:
    p_input = f.readline().rstrip('\n')


ORDER = "roygbv"

def step(state: str, waypoint: str, order: str = ORDER) -> int:
    """Gives the distance to a waypoint from the current state"""
    i1 = order.index(state)
    i2 = order.index(waypoint)
    if i2 - i1 > 0:
        steps = i2 - i1
    else:
        steps = 6 + i2 - i1
    return steps


def setup(order: str = ORDER) -> dict[str, dict[str, int]]:
    r, o, y, g, b, v = {}, {}, {}, {}, {}, {}
    maps = {
            "r": r,
            "o": o,
            "y": y,
            "g": g,
            "b": b,
            "v": v,
            }
    for label, m in maps.items():
        for char in order:
            steps = step(label, char)
            m[char] = steps
    return maps

def solution(p_input: str, order: str = ORDER) -> int:
    maps = setup()
    state: str = order[0]
    result = 0
    for waypoint in p_input:
        result += maps[state][waypoint]
        state = waypoint
    return result

def solution_part_2(p_input: str, order: str = ORDER) -> int:
    """
    How do we optimise the input for maximum distance?

    Each waypoint takes us to that position. Once we're at the position,
    the optimal step is to always go to the next of the same waypoint, if possible.

    The only thing that varies then is which order to run the waypoint groups in.

    The only waypoints that don't add 6 to the result are those that are different
    to the previous waypoint. How do we maximise this difference?

    After counting the frequencies of each waypoint, there's only 6! orderings of
    waypoint groups that need to be tried. We could brute force it.

    Would a greedy approach work?
    Let's say we're starting on r, and we have to visit b and g.
    Greedy: r->b->g : 4+5=9
    Non-greedy: r->g->b : 3+1=4
    I think greedy works because you basically want to skip as many waypoints as you can.
    Taking the greedy option can be seen as skipping as many waypoints as possible.
    If you don't skip, then the further waypoint is now ahead of us within the same cycle,
    instead of having to progress to the next cycle to find the next waypoint.

    Greedy is definitely the correct approach. Upon reading the question again,
    that's what it specifically asks for. It doesn't ask for the highest total distance,
    but they are both the same thing.
    """
    waypoint_counts = defaultdict(int) 
    for waypoint in p_input:
        waypoint_counts[waypoint] += 1
    state: str = order[0]
    result = 0
    while waypoint_counts:
        max_step = 0 
        next_state = ""
        for waypoint in waypoint_counts:
            if step(state, waypoint) > max_step:
                next_state, max_step = waypoint, step(state, waypoint)
        assert max_step > 0
        assert next_state
        n = waypoint_counts.pop(next_state)
        result += step(state, next_state) + (n - 1) * len(order)
        state = next_state
    return result



print(solution(p_input))

print(solution_part_2(p_input))

