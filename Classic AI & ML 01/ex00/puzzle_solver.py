
import sys
import random

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def get_start():
    if len(sys.argv) == 1:
        return tuple(random.sample(range(9), 9))

    try:
        puzzle = tuple(int(x) for x in sys.argv[1:])
    except ValueError:
        puzzle = ()

    if sorted(puzzle) != [0, 1, 2, 3, 4, 5, 6, 7, 8]:
        print("Error: give the numbers 0 to 8, each one once", file=sys.stderr)
        sys.exit(1)

    return puzzle


def show(puzzle):
    for index, item in enumerate(puzzle):
        if index in [2, 5, 8]:
            print(f"{item}")
        else:
            print(item,end=" ")
    print("\n")


def get_moves(puzzle):
    i = puzzle.index(0)
    row = i // 3
    col = i % 3
    moves = []

    # up
    if row > 0: 
        new = list(puzzle)
        new[i], new[i - 3] = new[i - 3], new[i]
        moves.append(tuple(new))

    # down
    if row < 2:
        new = list(puzzle)
        new[i], new[i + 3] = new[i + 3], new[i]
        moves.append(tuple(new))

    # left
    if col > 0:
        new = list(puzzle)
        new[i], new[i - 1] = new[i - 1], new[i]
        moves.append(tuple(new))

    # right
    if col < 2:
        new = list(puzzle)
        new[i], new[i + 1] = new[i + 1], new[i]
        moves.append(tuple(new))

    return moves


def solve(start):
    queue = [start]         
    parent = {start: None}  
    head = 0                

    while head < len(queue):
        puzzle = queue[head]
        head += 1


        if puzzle == GOAL:
            path = []
            while puzzle != start:
                path.append(puzzle)
                puzzle = parent[puzzle]
            path.reverse()
            return path


        for next_puzzle in get_moves(puzzle):
            if next_puzzle not in parent:
                parent[next_puzzle] = puzzle
                queue.append(next_puzzle)

    return None



start = get_start()

print("Initial state of the puzzle:")
show(start)

print("Solving the puzzle...")
res = solve(start)
if res is None:
    print("\nPuzzle is unsolvable!")

else:    
    print(f"Solution found in {len(res)} steps.\n")
    for i in range(len(res)):
        print(f"Step {i + 1}:")
        show(res[i])


        




