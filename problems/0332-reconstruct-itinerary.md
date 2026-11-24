# 332. Reconstruct Itinerary

**LeetCode:** [Reconstruct Itinerary](https://leetcode.com/problems/reconstruct-itinerary/) · **Difficulty:** Hard

Using every flight ticket exactly once is the same as finding an Eulerian path: a route that uses every edge of a graph once.

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | paper | [S1] |
| Earliest source | Leonhard Euler, "Solutio problematis ad geometriam situs pertinentis", 1736 (the Seven Bridges of Königsberg) | [S1] |
| Year first posed | 1736 | [S1] |
| Problem creator | Leonhard Euler | [S1] |
| First solver | Carl Hierholzer, 1873 (first complete proof, with a method to build the route) | [S1], [S2] |
| Algorithm and inventor | Hierholzer's algorithm: join closed loops into one route, linear time | [S1] |
| Years to an efficient solution | 137 years (1736 to 1873) | [S1] |
| Research result? | yes | [S1] |
| Trace status | found | |
| Confidence | high | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [207. Course Schedule](https://leetcode.com/problems/course-schedule/) | Another classic graph walk built on depth-first search. |

## The story

The city of Königsberg had seven bridges. People asked whether you could walk across each one exactly once. In 1736, Leonhard Euler proved you could not [S1]. He showed that a route like that needs the right number of bridges at each point [S1].

Euler said when a route exists, but not fully how to build one. Carl Hierholzer gave the first complete proof and a method to build the route. It was published in 1873, after his death [S1] [S2]. His method is the one used to solve this LeetCode problem.

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Leonhard Euler | Problem creator | 1736 | First discussed these routes while solving the Königsberg bridge problem. | [S1] | high |
| Carl Hierholzer | First solver | 1873 | First complete proof, published after his death; linear-time construction. | [S1], [S2] | high |
| Fleury | Research contributor | 1883 | A slower alternative method. | [S1] | high |

## What we could not find

- Who first wrote the airline-ticket version.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Eulerian path](https://en.wikipedia.org/wiki/Eulerian_path) | Euler 1736 and the even-degree condition; Hierholzer 1873, posthumous, linear time; Fleury 1883 | Loads. Supports all of them. |
| S2 | [Springer: Hierholzer, *Mathematische Annalen* 6 (1873)](https://link.springer.com/article/10.1007/BF01442866) | Title, *Mathematische Annalen* 6, pages 30–32, March 1873 | Loads. Supports it. The page also lists Chr. Wiener as an author. |
