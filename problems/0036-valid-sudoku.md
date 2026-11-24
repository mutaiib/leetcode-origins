# 36. Valid Sudoku

**LeetCode:** [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) · **Difficulty:** Medium

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | book (puzzle magazine) | [S1] |
| Earliest source | "Number Place", *Dell Pencil Puzzles & Word Games* #16, May 1979, page 6 | [S1] |
| Year first posed | 1979 | [S1] |
| Problem creator | Howard Garns, a retired architect, made the puzzle. The check-a-board coding exercise has no known author. | [S1] |
| First solver | Not applicable | |
| Algorithm and inventor | One pass over the board with a set for each row, column and box. No inventor found. | none |
| Years to an efficient solution | Not applicable | |
| Research result? | No for this exercise. A related question, the fewest clues a puzzle can have, was a research result (17, proved in 2012). | [S3] |
| Trace status | found (the puzzle), missing (the exercise) | |
| Confidence | high | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [37. Sudoku Solver](https://leetcode.com/problems/sudoku-solver/) | Solves the puzzle instead of checking it. Uses the same row, column and box checks. |

## The story

The puzzle first appeared in May 1979, as "Number Place" in *Dell Pencil Puzzles & Word Games* [S1]. The creator was Howard Garns, a retired architect who was 74 at the time [S1]. Puzzle editor Will Shortz identified him. Garns's name appeared in every Dell issue with a Number Place puzzle, and in none without one [S1].

In 1984, the Japanese puzzle company Nikoli found the Dell puzzle and published its own version [S1] [S2]. Its president, Maki Kaji, shortened the Japanese name to "Sudoku" [S1]. *The Times* in London started printing it in November 2004, and the craze spread from there [S2].

Checking a board is simple. The harder questions were mathematical. In 2012, Gary McGuire, Bastian Tugemann and Gilles Civario used a large computer search to prove that no valid Sudoku has only 16 clues. So 17 is the minimum [S3].

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Howard Garns | Problem creator (the puzzle) | 1979 | Created Number Place at age 74. | [S1] | high |
| Will Shortz | Research contributor | Not found | Identified Garns from Dell's records. | [S1] | high |
| Maki Kaji (Nikoli) | Popularizer (named it) | 1984 | Brought it to Japan and shortened the name to Sudoku. | [S1], [S2] | high |
| Wayne Gould | Popularizer | 2004 | Got *The Times* to print it, starting November 12, 2004. | [S2] | medium |
| Gary McGuire, Bastian Tugemann, Gilles Civario | Research contributor | 2012 | Proved there is no 16-clue Sudoku. | [S3] | high |

## What we could not find

- Who first turned board checking into a programming exercise.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Ed Pegg Jr., "Sudoku Variations", MAA Math Games, September 2005](https://mathpuzzle.com/MAA/41-Sudoku%20Variations/mathgames_09_05_05.html) | May 1979 Dell issue #16, page 6; Garns, age 74; Shortz's identification; Nikoli 1984; Kaji named it | Loads. Supports all of them. |
| S2 | [Wikipedia: Sudoku](https://en.wikipedia.org/wiki/Sudoku) | Nikoli April 1984; Gould; *The Times*, November 12, 2004 | Loads. Supports them. |
| S3 | [McGuire, Tugemann and Civario, arXiv 1201.0749](https://arxiv.org/abs/1201.0749) | No 16-clue Sudoku, so the minimum is 17; submitted January 2012 | Loads. Supports it. |
