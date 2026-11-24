# 207. Course Schedule

**LeetCode:** [Course Schedule](https://leetcode.com/problems/course-schedule/) · **Difficulty:** Medium

The question is whether a set of "take A before B" rules has a valid order. That is the same as asking for a topological sort.

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | paper | [S1] |
| Earliest source | Arthur B. Kahn, "Topological sorting of large networks", *Communications of the ACM* 5(11), 1962 | [S1] |
| Year first posed | Early 1960s, in project scheduling (PERT) | [S1] |
| Problem creator | Not found. M. P. Jarnagin wrote a 1960 Navy report on checking PERT networks. | [S1] |
| First solver | Arthur B. Kahn, 1962 (the method in common use) | [S1] |
| Algorithm and inventor | Kahn's algorithm (repeatedly take a node with no prerequisites), or depth-first search, first in print by Robert Tarjan in 1976 | [S1] |
| Years to an efficient solution | 0. Kahn's method is already linear time. | [S1] |
| Research result? | yes | [S1] |
| Trace status | found | |
| Confidence | medium | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [210. Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Same input, but you return the order. |
| [269. Alien Dictionary](https://leetcode.com/problems/alien-dictionary/) | Build the "comes before" rules from words, then sort them. |

## The story

In the early 1960s, topological sorting was studied for PERT, a way to schedule projects. A PERT chart is a set of tasks where some must finish before others start [S1]. Checking that such a chart had no loops was a real problem. M. P. Jarnagin wrote about it in a 1960 U.S. Naval Weapons Laboratory report [S1].

In 1962, Arthur Kahn published "Topological sorting of large networks" [S1]. His method is the one most people learn: take a task with no prerequisites, remove it, and repeat. If you get stuck before the end, there is a loop.

The depth-first search method seems to have first appeared in print in a 1976 paper by Robert Tarjan [S1].

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| M. P. Jarnagin | Earlier idea | 1960 | Navy report on testing PERT networks for consistency. | [S1] | medium |
| Arthur B. Kahn | Algorithm inventor | 1962 | Published Kahn's algorithm. | [S1] | high |
| Robert E. Tarjan | Algorithm inventor | 1976 | First in print with the depth-first search method. | [S1] | medium |

## What we could not find

- Who first stated topological sorting as a general problem.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Topological sorting](https://en.wikipedia.org/wiki/Topological_sorting) | Kahn 1962 (CACM 5(11)); Tarjan 1976 DFS; early 1960s PERT; Jarnagin 1960 report | Loads. Supports all of them. |

Not yet checked: Kahn's 1962 paper itself.
