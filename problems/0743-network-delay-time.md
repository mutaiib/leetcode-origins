# 743. Network Delay Time

**LeetCode:** [Network Delay Time](https://leetcode.com/problems/network-delay-time/) · **Difficulty:** Medium

This is the LeetCode problem that most directly asks for Dijkstra's shortest path algorithm.

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | paper | [S1], [S2] |
| Earliest source | E. W. Dijkstra, "A note on two problems in connexion with graphs", *Numerische Mathematik* 1, 269–271, 1959 | [S2] |
| Year first posed | 1959 in print. Dijkstra designed the algorithm in 1956. | [S1] |
| Problem creator | Not found | none |
| First solver | Edsger W. Dijkstra (for non-negative edge weights) | [S1], [S2] |
| Algorithm and inventor | Dijkstra's algorithm with a priority queue. Fredman and Tarjan's Fibonacci heap (1984) gave the best known bound. | [S1] |
| Years to an efficient solution | 0 for the basic method. 25 years to the Fibonacci heap bound (1959 to 1984). | [S1] |
| Research result? | yes | [S1], [S2] |
| Trace status | found | |
| Confidence | high | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [787. Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | Shortest path with a limit on stops, often solved with Bellman–Ford instead. |
| [1631. Path With Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/) | Dijkstra on a grid, with a different cost rule. |
| [1584. Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) | Dijkstra's 1959 paper also solved this second problem. |

## The story

In 1956, Edsger Dijkstra was working at the Mathematical Center in Amsterdam. He wanted a problem that people who were not mathematicians could follow, to show off a new computer [S1]. He designed the algorithm during a coffee break at a café, "without pencil and paper". He later called it "a twenty-minute invention" [S1].

He published it three years later, in 1959 [S1] [S2]. The same short paper also solved a second problem: connecting points with the least total wire. That is the problem behind [1584](1584-min-cost-to-connect-all-points.md) [S1].

In 1984, Michael Fredman and Robert Tarjan made it faster with a new kind of priority queue, the Fibonacci heap [S1].

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Edsger W. Dijkstra | Algorithm inventor | 1956 (published 1959) | "A twenty-minute invention", designed in a café to demo the ARMAC computer. | [S1], [S2] | high |
| Michael Fredman, Robert Tarjan | Research contributor | 1984 | Fibonacci heaps; fastest known bound for this setting. | [S1] | high |

## What we could not find

- Who first stated the shortest path problem.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Dijkstra's algorithm](https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm) | 1956 at the Mathematical Center; ARMAC demo; café; "twenty-minute invention"; published 1959; second problem; Fredman and Tarjan 1984 | Loads. Supports all of them. The quotes come from a 2001 interview, which Wikipedia cites as CACM 53(8), 2010. |
| S2 | [Springer: Dijkstra, *Numerische Mathematik* 1 (1959)](https://link.springer.com/article/10.1007/BF01386390) | Title, author, Mathematisch Centrum Amsterdam, volume 1, pages 269–271, 1959 | Loads. Supports it. |
