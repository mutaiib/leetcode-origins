# 51. N-Queens

**LeetCode:** [N-Queens](https://leetcode.com/problems/n-queens/) · **Difficulty:** Hard

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | book (chess puzzle) | [S1] |
| Earliest source | Max Bezzel, the eight queens puzzle, 1848 | [S1] |
| Year first posed | 1848 (8 queens); 1850 (n queens) | [S1] |
| Problem creator | Max Bezzel, a chess composer (8 queens). Franz Nauck extended it to n queens. | [S1] |
| First solver | Franz Nauck, 1850 | [S1] |
| Algorithm and inventor | Backtracking. Dijkstra published a detailed depth-first backtracking version in 1972. | [S1] |
| Years to an efficient solution | Not applicable. Listing every solution takes exponential time. | |
| Research result? | yes | [S1] |
| Trace status | found | |
| Confidence | medium | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [52. N-Queens II](https://leetcode.com/problems/n-queens-ii/) | Count the solutions instead of listing them. |
| [37. Sudoku Solver](https://leetcode.com/problems/sudoku-solver/) | Backtracking with row, column and box checks. |

## The story

In 1848, the chess composer Max Bezzel published a puzzle: place eight queens on a chessboard so that no two attack each other [S1]. Franz Nauck published the first solutions in 1850 and extended the puzzle to any board size, n [S1]. Carl Friedrich Gauss also worked on it [S1].

In 1874, S. Günther proposed a method using determinants [S1]. A century later, in 1972, Edsger Dijkstra used the puzzle to teach structured programming. He published a detailed backtracking algorithm, the method LeetCode expects today [S1].

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Max Bezzel | Problem creator | 1848 | Published the eight queens puzzle. | [S1] | high |
| Franz Nauck | First solver | 1850 | First solutions; generalized to n queens. | [S1] | high |
| Carl Friedrich Gauss | Research contributor | Not found | Worked on the puzzle. | [S1] | medium |
| S. Günther | Research contributor | 1874 | Method using determinants. | [S1] | high |
| Edsger W. Dijkstra | Algorithm inventor | 1972 | Detailed depth-first backtracking, in *Structured Programming*. | [S1] | medium |

## What we could not find

- Where Bezzel published the puzzle. Our source does not name the journal.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Eight queens puzzle](https://en.wikipedia.org/wiki/Eight_queens_puzzle) | Bezzel 1848; Nauck 1850 solutions and n queens; Gauss; Günther 1874; Dijkstra 1972 backtracking | Loads. Supports all of them. Gives no reference for Bezzel or Gauss. |

We do not claim Dijkstra invented backtracking. Our source says only that he published a detailed version.
