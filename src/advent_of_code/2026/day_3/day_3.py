import os

def get_input(path: str) -> list[list[str]]:
    with open(os.path.join(os.path.dirname(__file__), path)) as f:
        forest = []
        for line in f:
            row = []
            for char in line:
                if char in ['.', '#']:
                    row.append(char)
            forest.append(row)
        return forest


def solution(input: list[list[str]]) -> int:
    """
    Find the number of squares made of trees in the forest.

    Naiive solution
    Keep track of coordinates x, y
    Each time we find a tree, keep going along the row to find all the other trees along that row
    Each time we do, calculate the width of the square, and check for trees in the other two corners
    If there are, add 1 to the resulting number of tree squares

    Is there some way to improve this with memoisation or dynamic programming?
    Are there any results that we could re-use?
        I think only if we happen to be checking for a square of the same width, using a
        tree from before as top left instead of top right, but i don't see anything we can do
        Checking the array again shouldn't take much time
    """

    tree = '#'
    ground = '.'

    result = 0 
    x, y = 0, 0

    x_lim, y_lim = len(forest[0]), len(forest)
    # Check all the possible top left corners for a square
    while y < y_lim-1:
        while x < x_lim-1:
            if forest[y][x] == tree:
                # check for tree square
                for w in range(1, x_lim-x):
                    if y + w >= y_lim:
                        break
                    if tree == forest[y][x+w] == forest[y+w][x] == forest[y+w][x+w]:
                        result += 1
            x += 1 
        x = 0
        y += 1
    return result

def solution_part2(input: list[list[str]]) -> int:
    """
    For this part, the squares can be rotated at any angle.

    My plan is to scan the forest once, like before, stopping at each tree, to check for a square.
    If the square is not rotated, this is the top left, otherwise, it's the top most tree in the square.

    Instead of just scanning the current row for a candidate top-right tree, we have to scan the whole forest.
    Each time we find a candidate second tree for the sqaure,
    it has a displacement from the top tree in x and y: d1, d2.
    Then we have to check for corresponding trees at the right.
    I will try to work out the position of all 4 trees in terms of x, y, d1, d2 in the below example


    With right -> x+, down -> y+
    In this example, d1=-2, d2=1.

    . . # . . . .               The first tree is at x, y
    # . . . . . .               The second tree is at x + d1, y + d2
    . . . # . . .               The third tree is at x + d2, y - d1
    . # . . . . .               The fourth tree is at x + d1 + d2, y - d1 + d2

    Let's try another example to see if this formula is correct
    In this example, the first tree we encounter when checking for a square is the
    rightmost tree, instead of the leftmost, giving

    d1=3, d2=2

    . . # . . . .       x, y
    . . . . . . .
    . . . . . # .       x + d1, y + d2
    # . . . . . .       x - d2, y + d1
    . . . . . . .
    . . . # . . .       x + d1 - d2, y + d1 + d2

    So the formula changes depending on if we find the rightmost tree or the leftmost tree first.
    Perhaps we get a consistent formula if we use absolute values? I think not, because then there are two mirror images
    of the square, and you wouldn't know which you are looking for

    . . # . .   . . # . .
    # . . . .   . . . . #
    . . . # .   . # . . .
    . # . . .   . . . # .

    So I think we just need to account for the two cases, whether we found the rightmost first or the leftmost first.
    Additionally, there's the regular square case from before.

    d1<0, d2>0
    . . # . . x         y  
    # . . . . x+d1      y+d2 
    . . . # . x+d2      y-d1 
    . # . . . x+d1+d2   y-d1+d2

    d1>0, d2>0
    . . # . . x         y
    . . . . # x+d1      y+d2
    . # . . . x-d2      y+d1
    . . . # . x+d1-d2   y+d1+d2

    d1>0, d2=0
    . # . # . x,y       x+d1, y+d2
    . . . . . 
    . # . # . x-d2,y+d1 x+d1-d2, y+d1+d2   

    The third case is equivalent to the second, so we don't need to explicitly account for it, we just need to check
    the sign of d1.
    We can skip other cases e.g. d1=0, d2>0 because this would be finding a bottom left corner, which is a square that would have
    already been checked if there was a top right corner, because we'd encounter that first.
    d2<0 can never occur.


    We need to stop scanning when we know that completing the square will take us out of bounds.
    Or alternatively, we can just catch index errors, and break there. It seems a bit easier.

    Realised i'm double counting, once we found a square with the right corner, we need to ignore the left corner and vice versa

    Realised I'm allowing negative indices, which aren't throwing an index error.
    """
    
    #for row in forest:
        #print(row)
    tree = '#'
    ground = '.'

    result = 0
    x, y = 0, 0

    x_lim, y_lim = len(forest[0]), len(forest)

    while y < y_lim-1:
        while x < x_lim-1:
            #print(f"x, y = {x}, {y}")
            #print(f"forest[y] = {forest[y]}")
            if forest[y][x] == tree:
                #print(f"Found top candidate at {x}, {y}")
                d1, d2 = 0, 0
                ignore = set() 
                while d2 < y_lim - y:
                    while d1 < x_lim - x - 1:
                        d1 += 1 
                        try:
                            if d1 < 0:
                                leftx, lefty = x+d1, y+d2
                                rightx, righty = x+d2, y-d1
                                botx, boty = x+d1+d2, y-d1+d2
                                if (rightx, righty) in ignore:
                                    continue
                                if any([xcoord >= x_lim or xcoord < 0 for xcoord in (rightx, botx)]):
                                    continue
                                if any([ycoord >= y_lim or ycoord < 0 for ycoord in (righty, boty)]):
                                    continue
                                corners = [
                                    forest[lefty][leftx],
                                    forest[righty][rightx],
                                    forest[boty][botx],
                                ]
                            elif d1 > 0:
                                rightx, righty = x+d1, y+d2
                                leftx, lefty = x-d2, y+d1 
                                botx, boty = x+d1-d2, y+d1+d2
                                if (leftx, lefty) in ignore:
                                    continue
                                #print(f"Left corner {x-d2},{y+d1}: {forest[y+d1][x-d2]}")
                                if any([xcoord >= x_lim or xcoord < 0 for xcoord in (leftx, botx)]):
                                    continue
                                if any([ycoord >= y_lim or ycoord < 0 for ycoord in (lefty, boty)]):
                                    continue
                                corners = [
                                    forest[righty][rightx],
                                    forest[lefty][leftx],
                                    forest[boty][botx],
                                ]
                            else:
                                continue
                            #print(f"Checking corners at d1={d1}, d2={d2}: {corners}")
                            if all([tree == corner for corner in corners]):
                                #print("Square found")
                                result += 1
                                ignore.add((x+d1, y+d2))
                        except IndexError:
                            continue
                    d1 = -x-1
                    d2 += 1
            x+=1
        x = 0
        y += 1
    return result


for test_path in [
        #"tests/test_1.txt",
        #"tests/test_2.txt",
        #"tests/test_3.txt",
        #"tests/test_4.txt",
        #"tests/test_5.txt",
        #"tests/test_6.txt",
        #"tests/test_7.txt",
        #"tests/test_8.txt",
        "day_3_input.txt",
        ]:
    forest = get_input(test_path)
    print(solution(forest))
    print(solution_part2(forest))

