with open("day_3_input.txt") as f:
    forest = []
    for line in f:
        row = []
        for char in line:
            if char in ['.', '#']:
                row.append(char)
        forest.append(row)


def solution(input: list[list[str]] = forest) -> int:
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
            if forest[x][y] == tree:
                # check for tree square
                for w in range(1, x_lim-x):
                    if y + w >= y_lim:
                        break
                    if tree == forest[x+w][y] == forest[x][y+w] == forest[x+w][y+w]:
                        result += 1
            x += 1 
        x = 0
        y += 1
    return result

print(solution())

