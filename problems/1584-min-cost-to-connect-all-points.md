# 1584. Min Cost to Connect All Points

**LeetCode:** [Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) · **Difficulty:** Medium

This problem asks for a minimum spanning tree: the cheapest set of links that connects every point.

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | paper | [S1], [S2] |
| Earliest source | Otakar Borůvka, "O jistém problému minimálním", *Práce Moravské přírodovědecké společnosti* 3, 37–58, 1926 | [S2] |
| Year first posed | 1926 | [S1], [S2] |
| Problem creator | Otakar Borůvka | [S1], [S2] |
| First solver | Otakar Borůvka | [S1], [S2] |
| Algorithm and inventor | Prim's algorithm (first found by Jarník, 1930) or Kruskal's algorithm (1956) | [S1], [S3] |
| Years to an efficient solution | 0. Borůvka's 1926 method was already efficient. | [S1] |
| Research result? | yes | [S1] |
| Trace status | found | |
| Confidence | high | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [743. Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Prim's method looks almost the same as Dijkstra's. Dijkstra's 1959 paper solved both. |
| [684. Redundant Connection](https://leetcode.com/problems/redundant-connection/) | Union-find, the tool that makes Kruskal's method fast. |

## The story

In 1926, the Czech mathematician Otakar Borůvka wanted to design an electricity network for Moravia that used as little wire as possible [S1] [S2]. His paper gave the first algorithm for the problem [S1].

The problem was then found again and again. Vojtěch Jarník described a different method in 1930 [S1]. Joseph Kruskal published his method in 1956 [S3]. Robert Prim rediscovered Jarník's method in 1957, and Edsger Dijkstra did the same in 1959 [S1].

Researchers are still working on it. In 1995, Karger, Klein and Tarjan found a randomized method that runs in linear time [S1].

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Otakar Borůvka | Problem creator | 1926 | First algorithm, for an electricity network in Moravia. | [S1], [S2] | high |
| Vojtěch Jarník | Algorithm inventor | 1930 | Invented the method later called Prim's algorithm. | [S1] | high |
| Joseph Kruskal | Algorithm inventor | 1956 | Published Kruskal's algorithm. | [S3] | high |
| Robert C. Prim | Algorithm inventor | 1957 | Rediscovered Jarník's method. | [S1] | high |
| Edsger W. Dijkstra | Algorithm inventor | 1959 | Rediscovered it again. | [S1] | high |
| David Karger, Philip Klein, Robert Tarjan | Research contributor | 1995 | Randomized linear-time algorithm. | [S1] | high |

## What we could not find

- Nothing important. The history is well documented in Graham and Hell's 1985 paper, cited by [S1], which we have not read.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Minimum spanning tree](https://en.wikipedia.org/wiki/Minimum_spanning_tree) | Borůvka 1926 first algorithm, Moravia; Jarník 1930; Prim 1957; Dijkstra 1959; Karger, Klein and Tarjan 1995 | Loads. Supports all of them. Gives no year for Kruskal. |
| S2 | [Wikipedia: Borůvka's algorithm](https://en.wikipedia.org/wiki/Bor%C5%AFvka%27s_algorithm) | 1926 paper title, journal, pages; electricity network for Moravia | Loads. Supports it. |
| S3 | [Wikipedia: Kruskal's algorithm](https://en.wikipedia.org/wiki/Kruskal%27s_algorithm) | Kruskal 1956, *Proceedings of the AMS* 7(1) | Loads. Supports it. |
