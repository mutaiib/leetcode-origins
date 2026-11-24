# 684. Redundant Connection

**LeetCode:** [Redundant Connection](https://leetcode.com/problems/redundant-connection/) · **Difficulty:** Medium

The standard solution uses union-find (a disjoint-set structure): add edges one at a time and report the first one that joins two nodes already connected.

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | folklore (exercise); paper (data structure) | [S1] |
| Earliest source | Bernard Galler and Michael Fischer first described disjoint-set forests in 1964. | [S1] |
| Year first posed | Not found for the exercise. 1964 for the data structure. | [S1] |
| Problem creator | Not found | none |
| First solver | Not found | none |
| Algorithm and inventor | Union-find, by Galler and Fischer (1964) | [S1] |
| Years to an efficient solution | 11 years to the tight time bound (1964 to Tarjan, 1975) | [S1] |
| Research result? | yes (the data structure) | [S1] |
| Trace status | partial | |
| Confidence | medium | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [323. Number of Connected Components](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/) | Same union-find, counting groups instead. |
| [1584. Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) | Kruskal's method uses union-find to skip edges that would form a loop. |

## The story

Union-find looks like a simple trick, but proving how fast it is took researchers over 25 years.

Bernard Galler and Michael Fischer first described the structure in 1964 [S1]. In 1973, John Hopcroft and Jeffrey Ullman gave a first strong bound on its speed [S1]. In 1975, Robert Tarjan proved the exact bound. It uses the inverse Ackermann function, which grows extremely slowly [S1]. In 1989, Michael Fredman and Michael Saks proved that no structure of this kind can do better [S1].

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Bernard A. Galler, Michael J. Fischer | Algorithm inventor | 1964 | First described disjoint-set forests. | [S1] | high |
| John Hopcroft, Jeffrey Ullman | Research contributor | 1973 | Bounded the time by the iterated logarithm. | [S1] | high |
| Robert Tarjan | Research contributor | 1975 | First proved the tight inverse Ackermann bound. | [S1] | high |
| Michael Fredman, Michael Saks | Research contributor | 1989 | Proved the structure is optimal. | [S1] | high |

## What we could not find

- Who first wrote the "find the extra edge" exercise.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Disjoint-set data structure](https://en.wikipedia.org/wiki/Disjoint-set_data_structure) | Galler and Fischer 1964; Hopcroft and Ullman 1973; Tarjan 1975 tight bound; Fredman and Saks 1989 | Loads. Supports all of them. |
