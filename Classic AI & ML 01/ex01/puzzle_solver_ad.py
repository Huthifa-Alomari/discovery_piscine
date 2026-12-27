import sys
import random


GOAL: tuple[int, ...] = (1, 2, 3, 4, 5, 6, 7, 8, 0)

RED = "\033[1;91m"
GREEN = "\033[1;92m"
YELLOW = "\033[93m"
CYAN = "\033[1;96m"
BLUE = "\033[1;94m"
MAGENTA = "\033[1;95m"
RESET = "\033[0m"


def paint(text: object, color: str) -> str:
    """Add a color to the text, only when printing in a terminal."""
    if not sys.stdout.isatty():
        return str(text)
    return f"{color}{text}{RESET}"


def get_start() -> tuple[int, ...]:
    """Get the initial puzzle from arguments or generate a random one."""
    if len(sys.argv) == 1:
        return tuple(random.sample(range(9), 9))

    try:
        puzzle = tuple(int(x) for x in sys.argv[1:])
    except ValueError:
        puzzle = ()

    if sorted(puzzle) != list(range(9)):
        print(
            paint("Error: give the numbers 0 to 8, each one once", RED),
            file=sys.stderr,
        )
        sys.exit(1)

    return puzzle


def show(puzzle: tuple[int, ...]) -> None:
    """Display the puzzle as a 3x3 grid."""
    for index, item in enumerate(puzzle):
        text = paint(item, RED if item == 0 else BLUE)
        if index % 3 == 2:
            print(text)
        else:
            print(text, end=" ")
    print()


def get_moves(puzzle: tuple[int, ...]) -> list[tuple[int, ...]]:
    """Return all valid states reachable in one move."""
    index = puzzle.index(0)
    row = index // 3
    col = index % 3
    moves: list[tuple[int, ...]] = []

    # Up
    if row > 0:
        new = list(puzzle)
        new[index], new[index - 3] = new[index - 3], new[index]
        moves.append(tuple(new))

    # Down
    if row < 2:
        new = list(puzzle)
        new[index], new[index + 3] = new[index + 3], new[index]
        moves.append(tuple(new))

    # Left
    if col > 0:
        new = list(puzzle)
        new[index], new[index - 1] = new[index - 1], new[index]
        moves.append(tuple(new))

    # Right
    if col < 2:
        new = list(puzzle)
        new[index], new[index + 1] = new[index + 1], new[index]
        moves.append(tuple(new))

    return moves


def solve(start: tuple[int, ...]) -> list[tuple[int, ...]] | None:
    """Find a shortest solution using Depth-First Branch and Bound."""
    limit = 40
    best: list[tuple[int, ...]] | None = None
    depth: dict[tuple[int, ...], int] = {start: 0}

    def search(
        puzzle: tuple[int, ...],
        path: list[tuple[int, ...]],
    ) -> None:
        nonlocal limit, best

        if puzzle == GOAL:
            print(paint(f"Solving in {len(path)} moves", YELLOW))
            best = path.copy()
            limit = len(path) - 1
            return

        if len(path) >= limit:
            return

        moves = len(path) + 1

        for next_puzzle in get_moves(puzzle):
            if next_puzzle not in depth or moves < depth[next_puzzle]:
                depth[next_puzzle] = moves
                path.append(next_puzzle)
                search(next_puzzle, path)
                path.pop()

    search(start, [])

    return best


def main() -> None:
    """Run the puzzle solver."""
    start = get_start()

    print(paint("Initial state of the puzzle:", MAGENTA))
    show(start)

    print(paint("Solving the puzzle...", MAGENTA))
    result = solve(start)

    if result is None:
        print(paint("Puzzle is unsolvable!", RED))
        return

    print(paint(f"Shortest path found: {len(result)} moves\n", GREEN))

    for index, puzzle in enumerate(result, start=1):
        print(paint(f"Step {index}:", CYAN))
        show(puzzle)


if __name__ == "__main__":
    main()
