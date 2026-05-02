# Matchstick solver

Came across [this game](https://mathstick.github.io) on hacker news and my mind started racing on an
algorithm to solve it.

## Running

Input your equation using "x" for multiply if needed.

```bash
python3 -m main "8x8-9=53"
```

### Flags

- `-m --moves` - Number of moves to make. Defaults to 1.

## Basic Solving Algorithm

Each digit and operator can only become a set number of other digits or operators.
In the graph below, a `-` represents removing a matchstick and a `+` represents adding one. A sequence like `-+` represents moving one matchstick within the same digit. Other sequences like `--` or `++` represent removing two or adding two matchsticks. This becomes important in later puzzles where you are able to move more than one stick.

```mermaid
flowchart LR

0 -->|----| 1
0 -->|--+| 2
0 -->|--+| 3
0 -->|---+| 4
0 -->|--+| 5
0 -->|-+| 6
0 -->|---| 7
0 -->|+| 8
0 -->|-+| 9

1 -->|++++| 0
1 -->|-++++| 2
1 -->|+++| 3
1 -->|++| 4
1 -->|-++++| 5
1 -->|-+++++| 6
1 -->|+| 7
1 -->|++++| 8
1 -->|++++| 9

2 -->|-++| 0
2 -->|----+| 1
2 -->|-+| 3
2 -->|---++| 4
2 -->|--++| 5
2 -->|-++| 6
2 -->|---+| 7
2 -->|++| 8
2 -->|-++| 9

3 -->|-++| 0
3 -->|---| 1
3 -->|-+| 2
3 -->|--+| 4
3 -->|-+| 5
3 -->|-++| 6
3 -->|--| 7
3 -->|++| 8
3 -->|+| 9

4 -->|-+++| 0
4 -->|--| 1
4 -->|--+++| 2
4 -->|-++| 3
4 -->|-++| 5
4 -->|-+++| 6
4 -->|--+| 7
4 -->|+++| 8
4 -->|++| 9

5 -->|-++| 0
5 -->|----+| 1
5 -->|--++| 2
5 -->|-+| 3
5 -->|--+| 4
5 -->|+| 6
5 -->|---+| 7
5 -->|++| 8
5 -->|+| 9

6 -->|-+| 0
6 -->|----| 1
6 -->|--+| 2
6 -->|--+| 3
6 -->|---+| 4
6 -->|-| 5
6 -->|----+| 7
6 -->|+| 8
6 -->|-+| 9

7 -->|+++| 0
7 -->|-| 1
7 -->|-+++| 2
7 -->|++| 3
7 -->|-++| 4
7 -->|-+++| 5
7 -->|-++++| 6
7 -->|++++| 8
7 -->|+++| 9

8 -->|-| 0
8 -->|-----| 1
8 -->|--| 2
8 -->|--| 3
8 -->|---| 4
8 -->|--| 5
8 -->|-| 6
8 -->|----| 7
8 -->|-| 9

9 -->|-+| 0
9 -->|----| 1
9 -->|--+| 2
9 -->|-| 3
9 -->|--| 4
9 -->|-| 5
9 -->|-+| 6
9 -->|---| 7
9 -->|+| 8

+ -->|-| -
- -->|+| +
x -->|-| /
/ -->|+| x
```

From here we take our starting equation along with the number of steps we have and start building a search space.

For the following example we will use `8 + 3 = 5` with one move.

Since a single `-` and a `+` constitutes a move, we only need to build a graph where the total number of changes is one of each.

Starting with the first number, we calculate all the single moves we can make.

```mermaid
flowchart TD
s["8 + 3 = 5"]

s -->|8-+| n0["0 + 3 = 5"]
s -->|8-+| n1["5 + 3 = 5"]
s -->|8-+| n2["6 + 3 = 5"]
```

We then repeat for the next number.

```mermaid
flowchart TD
s["8 + 3 = 5"]

s -->|8-+| n0["0 + 3 = 5"]
s -->|8-+| n1["5 + 3 = 5"]
s -->|8-+| n2["6 + 3 = 5"]

s -->|3-+| n3["8 + 2 = 5"]
s -->|3-+| n4["8 + 5 = 5"]
```

And again for the last number.

```mermaid
flowchart TD
s["8 + 3 = 5"]

s -->|8-+| n0["0 + 3 = 5"]
s -->|8-+| n1["5 + 3 = 5"]
s -->|8-+| n2["6 + 3 = 5"]

s -->|3-+| n3["8 + 2 = 5"]
s -->|3-+| n4["8 + 5 = 5"]

s -->|5-+| n6["8 + 3 = 3"]

s -->|8-| n10["0 + 3 = 5"]
s -->|8-| n11["6 + 3 = 5"]
s -->|8-| n12["9 + 3 = 5"]
```

At this point we have exhausted single move transformations on single numbers. Now we need to consider moving one stick from a number or operator to a different number or operator.

Again start by enumerating the moves where removing a stick from the first number results in a new valid number.

```mermaid
flowchart TD
s["8 + 3 = 5"]

s -->|8-| n10["0 + 3 = 5"]
s -->|8-| n11["6 + 3 = 5"]
s -->|8-| n12["9 + 3 = 5"]
```

We then for each operator and number extend the chart by all the moves where adding one stick creates a valid number. Only the 5 has valid numbers after adding one stick.

```mermaid
flowchart TD
s["8 + 3 = 5"]

s -->|8-| n10["0 + 3 = 5"]
s -->|8-| n11["6 + 3 = 5"]
s -->|8-| n12["9 + 3 = 5"]

n10 -->|5+| n13["0 + 3 = 6"]
n10 -->|5+| n14["0 + 3 = 9"]

n11 -->|5+| n15["6 + 3 = 6"]
n11 -->|5+| n16["6 + 3 = 9"]

n12 -->|5+| n17["9 + 3 = 6"]
n12 -->|5+| n18["9 + 3 = 9"]
```

We repeat for other operators and numbers. In this case only the "+" operator has one stick that can be removed. The 3 and 5 have no valid moves.

```mermaid
flowchart TD
s["8 + 3 = 5"]

s -->|'+' -| n7["8 - 3 = 5"]

n7 -->|5+| n8["8 - 3 = 6"]
n7 -->|5+| n9["8 - 3 = 9"]
```

Here is the full graph

```mermaid
flowchart TD
s["8 + 3 = 5"]

s -->|8-+| n0["0 + 3 = 5"]
s -->|8-+| n1["5 + 3 = 5"]
s -->|8-+| n2["6 + 3 = 5"]

s -->|3-+| n3["8 + 2 = 5"]
s -->|3-+| n4["8 + 5 = 5"]

s -->|5-+| n6["8 + 3 = 3"]

s -->|8-| n10["0 + 3 = 5"]
s -->|8-| n11["6 + 3 = 5"]
s -->|8-| n12["9 + 3 = 5"]

n10 -->|5+| n13["0 + 3 = 6"]
n10 -->|5+| n14["0 + 3 = 9"]

n11 -->|5+| n15["6 + 3 = 6"]
n11 -->|5+| n16["6 + 3 = 9"]

n12 -->|5+| n17["9 + 3 = 6"]
n12 -->|5+| n18["9 + 3 = 9"]

s -->|'+' -| n7["8 - 3 = 5"]

n7 -->|5+| n8["8 - 3 = 6"]
n7 -->|5+| n9["8 - 3 = 9"]
```

Now that we have all the leaves, we check each to see which is a valid calculation. In this case "6 + 3 = 9" is correct by removing one from the original 8 and adding it to the 5.

To extend this to larger numbers or more moves, we follow the same algorithm of combining removals and additions as moves into a graph as needed till we reach leaves. A leaf is reached when there is no more moves to be made.
