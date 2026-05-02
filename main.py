import argparse

# Given a number, returns the number of sticks to remove and add to get to the next number
MOVE_MAP = {
    "0": {
        "1": (4, 0),
        "2": (2, 1),
        "3": (2, 1),
        "4": (3, 1),
        "5": (2, 1),
        "6": (1, 1),
        "7": (3, 0),
        "8": (0, 1),
        "9": (1, 1),
    },
    "1": {
        "0": (0, 4),
        "2": (1, 4),
        "3": (0, 3),
        "4": (0, 2),
        "5": (1, 4),
        "6": (1, 5),
        "7": (0, 1),
        "8": (0, 4),
        "9": (0, 4),
    },
    "2": {
        "0": (1, 2),
        "1": (4, 1),
        "3": (1, 1),
        "4": (2, 3),
        "5": (2, 2),
        "6": (1, 2),
        "7": (3, 1),
        "8": (0, 2),
        "9": (1, 2),
    },
    "3": {
        "0": (1, 2),
        "1": (3, 0),
        "2": (1, 1),
        "4": (2, 1),
        "5": (1, 1),
        "6": (1, 2),
        "7": (2, 0),
        "8": (0, 2),
        "9": (0, 1),
    },
    "4": {
        "0": (1, 3),
        "1": (2, 0),
        "2": (2, 3),
        "3": (1, 2),
        "5": (1, 2),
        "6": (1, 3),
        "7": (2, 1),
        "8": (0, 3),
        "9": (0, 2),
    },
    "5": {
        "0": (1, 2),
        "1": (4, 1),
        "2": (2, 2),
        "3": (1, 1),
        "4": (2, 1),
        "6": (0, 1),
        "7": (3, 1),
        "8": (0, 2),
        "9": (0, 1),
    },
    "6": {
        "0": (1, 1),
        "1": (4, 0),
        "2": (2, 1),
        "3": (2, 1),
        "4": (3, 1),
        "5": (1, 0),
        "7": (4, 1),
        "8": (0, 1),
        "9": (1, 1),
    },
    "7": {
        "0": (0, 3),
        "1": (1, 0),
        "2": (1, 3),
        "3": (0, 2),
        "4": (1, 2),
        "5": (1, 3),
        "6": (1, 4),
        "8": (0, 4),
        "9": (0, 3),
    },
    "8": {
        "0": (1, 0),
        "1": (5, 0),
        "2": (2, 0),
        "3": (2, 0),
        "4": (3, 0),
        "5": (2, 0),
        "6": (1, 0),
        "7": (4, 0),
        "9": (1, 0),
    },
    "9": {
        "0": (1, 1),
        "1": (4, 0),
        "2": (2, 1),
        "3": (1, 0),
        "4": (2, 0),
        "5": (1, 0),
        "6": (1, 1),
        "7": (3, 0),
        "8": (0, 1),
    },
    "+": {"-": (1, 0)},
    "-": {"+": (0, 1)},
    "x": {"/": (1, 0)},
    "/": {"x": (0, 1)},
}


def can_make_move(moves: int, sticks: int, remove: int, add: int) -> bool:
    """Checks if a move can be made given the current number of sticks.

    Args:
        moves (int): Number of moves left to make.
        sticks (int): Number of sticks currently free in the equation.
        remove (int): Number of sticks to remove for the move.
        add (int): Number of sticks to add for the move.

    Returns:
        bool: True if the move can be made, False otherwise.
    """
    return sticks <= moves and max(add, remove) <= moves and sticks - remove + add >= 0


def generate_leaves(equation: str, moves: int, sticks: int = 0) -> list[str]:
    """Given an equation, generates all other equations that can be made in the given moves.

    Args:
        equation (str): Starting equation.
        moves (int): Number of moves to make.
        sticks (int): Number of sticks currently free in the equation.

    Returns:
        list[str]: List of all equations that can be made in the given moves.
    """
    output: list[str] = []
    if moves == 0:
        if sticks == 0:
            output.append(equation)
    else:
        for i, char in enumerate(equation):
            if char in MOVE_MAP:
                # we swap remove, add here because we are tracking the number of sticks currently free in the equation,
                # so we need to add the sticks we remove and remove the sticks we add
                for next_char, (add, remove) in MOVE_MAP[char].items():
                    if can_make_move(moves, sticks, remove, add):
                        new_equation = equation[:i] + next_char + equation[i + 1 :]
                        output.extend(
                            generate_leaves(new_equation, moves - remove, sticks - remove + add)
                        )
    return output


def validate(equations: list[str]) -> list[str]:
    """Validates that an equation is correct.

    Args:
        equations (list[str]): Equations to test.

    Returns:
        list[str]: Equations that are correct.
    """
    output: list[str] = []
    for equation in equations:
        eq, result = equation.split("=")
        try:
            if eval(eq.replace("x", "*")) == int(result):
                output.append(equation)
        except SyntaxError:
            continue
        except ZeroDivisionError:
            continue
    return output


def solve(equation: str, moves: int) -> list[str]:
    """Find all correct questions that can be made in given moves.

    Args:
        equation (str): Starting equation.
        moves (int): Number of moves.

    Returns:
        list[str]: All correct equations that can be made in given moves.
    """
    return validate(generate_leaves(equation.replace(" ", ""), moves))


def main():
    parser = argparse.ArgumentParser(description="A solver for matchstick puzzles.")
    parser.add_argument("-m", "--moves", type=int, help="Number of moves to make", default=1)
    parser.add_argument("equation", type=str, help="The equation to solve")
    args = parser.parse_args()

    print(solve(args.equation, args.moves))


if __name__ == "__main__":
    main()
