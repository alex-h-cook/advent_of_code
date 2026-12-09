from pathlib import Path
with open(Path(__file__).parent / "input.txt") as f:
    BARCODES = [line.strip('\n') for line in f]
    GIANTBARCODE = "".join(BARCODES)
    #print(GIANTBARCODE)

INSTRUCTIONS = ['r', 'o', 'y', 'g', 'b', 'v']

def solution(barcodes: list[str]) -> int:
    """
    Instruction prints a single color.
    Printing repeats the list of instructions intul it hits the desired length.
    Cost is per-instruction, not per output length.
    The shorter the list of instructions, the better.
    You can't re-use instructions between barcodes.


    rgbrgbrgbr
    Potential instructions:
    rgbrgbrgbr (more expensive)
    rgb (cheapest)

    The fewest number of instructions is 3


    ?rv requires 2 instructions
    Potential instructions
    orv, grv, brv, ...
    vr (cheapest)
    
    For ?, the printer can produce any instruction we like.

    rgbrgbrgbr requires 1 instruction
    ?rv requires 2 instructions
    o??v???y requires 5 instructions
    ??b????? requires 1 instruction
    ??? requires a minimum 1 instruction
    
    Instructions can't be re-used between barcodes.
    I'm assuming this means we can re-use the instruction, but it will still
    add +1 to our total instructions used, it doesn't prevent us from using the same instruction twice.


    My instinct for how to solve:
    for each barcode, construct a tree that represents all the possible instructions that could solve this?
    Each time we come across a new character, check if we can achieve it and the rest of the barcode by
    looping through the content of the instruction that we have so far.
    If not, we have to go back and add another character to the instruction at the point where we started looping.
    Each time we encounter a ?, we try looping like usual, if we add the options for the new characters, 
    which could be any.

    I'm trying to think about if there's any point in representing our candidate instructions as a tree,
    or if we should just maintain a list of candidate instructions. A list would probably be easier, and I
    can't think of any time complexity speed up by using a tree. I think it would complicate everything for no
    reason.

    Example solution with a list:
    
    ?o??v???y
    go through character by character
    
    ? -> [r, o, y, g, b, v]
        Does looping work?
        N, N, N, N, N, N
    o -> [ro, oo, yo, go, bo, vo]
        Does looping work?
        N, N, N, N, N, N
    ? -> [ror, roo, roy, rog, rob, rov, oor, ...]
        N, N, N, N, N, N, N, ...

    Each time we encounter a question mark, the number of candidate instructions increases by a factor of 7.
    This solution is not scalable to large barcodes.
    """
    result = 0
    for barcode in barcodes:
        result += _min_instructions(barcode)
    return result


def _min_instructions(barcode: str) -> int:
    """
    Finds the minimum number of instructions required to print a barcode.
    """
    
    candidates: list[str] = []
     
    for i in range(len(barcode)+1):
        char = barcode[i] if i < len(barcode) else "X" #At this point we won't care about the next character, we're just testing the final round of candidates. 
        new_candidates = []
        #print(f"Candidates: {candidates}")
        print(f"Character {i} out of {len(barcode)}")
        if candidates:
            print(f"{len(candidates)} candidates are {len(candidates[0])} in length")
        for candidate in candidates:
            if _valid_instructions(candidate, barcode):
                return len(candidate)
            else:
                if char == "?":
                    for instr in INSTRUCTIONS:
                        new_candidates.append(candidate+instr)
                else:
                    new_candidates.append(candidate+char)
        candidates = new_candidates
        if not candidates:
            if char == '?':
                for instr in INSTRUCTIONS:
                    candidates.append(instr)
            else:
                candidates.append(char)
    raise Exception(f'Failed to find a valid set of instructions for {barcode}.')


def _valid_instructions(candidate: str, barcode: str) -> bool:
    """
    Returns true if instr can print barcode.
    """
    i = 0
    #print(f"Testing candidate instruction {candidate} for barcode {barcode}")
    for char in barcode:
        #print(f"i={i}, instr={candidate[i]}, bar={char}")
        if candidate[i] != char and char != '?':
            return False
        if i < len(candidate) - 1:
            i += 1
        else:
            i = 0
    return True


def solution_part_2(barcode: str = GIANTBARCODE) -> int:
    """
    Is there some kind of tweak we can make to the part 1 solution to make it more scalable?
    Or are we going to have to reinvent an entirely new solution.

    Currently, every time we process a new character in the barcode, we keep every previous candidate, but 
    with a new letter added, or we turn it into 6 new candidates, with each different letter for the '?'.
    
    Is there some way to keep the number of candidates lower?

    Maybe instead of making all possible candidates for each possible number of instructions,
    we can just work out if it's even possible to construct the barcode from that number of instructions,
    and if we find that it is, then we should already have the solution.
    """
    # Work out if a valid instruction string is possible
    for instructions_length in range(1, len(barcode) + 1):
        #∆print(f"Checking instructions length {instructions_length}")
        # We need to check every repeating position in the barcode can be represented as a single
        # character in the instructions.
        # i: index in the instruction string
        for i in range(instructions_length):
            #print(f"    Checking instruction {i}")
            # j: index in the barcode
            to_be_checked = []
            j = i
            while j < len(barcode):
                to_be_checked.append(j)
                j += instructions_length
            # Check all the positions corresponding to instruction j can be represented as a single character
            #print(f"        To be checked: {to_be_checked}")
            found_non_wildcard = False
            check_against = '?'
            failed = False
            for j in to_be_checked:

                """
                Rules:
                If we've found a non-? character, we need to check against it in all following characters
                Otherwise, any character is fine 
                """
                if not found_non_wildcard:
                    if barcode[j] != '?':
                        found_non_wildcard = True
                        check_against = barcode[j]
                        #print(f"        Found {barcode[j]}")
                else:
                    if barcode[j] != '?' and barcode[j] != check_against:
                        #print(f"        {barcode[j]} != {check_against}")
                        failed = True
                        break
            if failed:
                break
            
        if not failed:
            return instructions_length
    return -1


if __name__ == "__main__":
    #print(BARCODES)
    #print(solution(BARCODES))
    #print(solution([GIANTBARCODE]))
    print(sum([solution_part_2(b) for b in BARCODES]))
    print(solution_part_2(GIANTBARCODE))
    #print(solution(["yg"]))
