# 84. Largest Rectangle in Histogram

**LeetCode:** [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) · **Difficulty:** Hard

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | contest | [S1], [S2] |
| Earliest source | Problem H, University of Ulm Local Contest 2003 | [S1], [S2] |
| Year first posed | 2003 as a contest problem. A grid version was in print by 1998. | [S2], [S4] |
| Problem creator | Not found. The contest judges wrote it, but no source names them. | none |
| First solver | Not found | none |
| Algorithm and inventor | A stack of unfinished bars, O(n). No inventor found. Vandevoorde published a stack method for the grid version in 1998. | [S4] |
| Years to an efficient solution | Not known | none |
| Research result? | Partly. It sits next to research on the largest empty rectangle, which started in 1983. | [S5] |
| Trace status | partial | |
| Confidence | medium | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Bars of different heights. The stack version looks for the wall on each side. |
| [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | The same stack idea: for each item, find the next item that breaks the pattern. |
| [85. Maximal Rectangle](https://leetcode.com/problems/maximal-rectangle/) | The grid version. You can solve it by running this problem once per row. |

## The story

This problem was Problem H at the University of Ulm Local Contest in 2003 [S1] [S2]. The contest was a local round of the ACM ICPC, the international college programming contest [S3]. We could not read the original contest pages. The old Ulm contest address now redirects to an unrelated university page (checked 2026-11-24).

The idea is older than the contest. In April 1998, David Vandevoorde published "The Maximal Rectangle Problem" in Dr. Dobb's Journal [S4]. He solved the grid version with a stack, in time proportional to the grid size. He wrote that Susan Rodger first showed him the problem in an algorithms course [S4].

Research on a related problem, the largest empty rectangle among a set of points, began with Naamad, Lee and Hsu in 1983 [S5].

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Ulm contest judges (names not found) | Problem creator | 2003 | Judge sites list "University of Ulm Local Contest 2003", Problem H, as the source. | [S1], [S2] | medium |
| Wanderley Guimarães | Archiver | Not shown | SPOJ lists him as "Added by". That makes him the archiver, not the creator. | [S1] | high |
| David Vandevoorde | Earlier idea | 1998 | Published a stack solution for the largest rectangle of 1s in a grid. | [S4] | high |
| Susan Rodger | Earlier idea | Before 1998 | Vandevoorde says she first showed him the grid problem. | [S4] | medium |
| A. Naamad, D. T. Lee, W.-L. Hsu | Earlier idea | 1983 | Wikipedia says they first discussed the largest empty rectangle problem. | [S5] | medium |

## What we could not find

- Who wrote the Ulm 2003 problem, and the contest date.
- Who first published the O(n) stack solution for the histogram itself.
- When SPOJ added the problem. The SPOJ page shows no date.
- Any version of the histogram problem older than 2003.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [SPOJ: HISTOGRA](https://www.spoj.com/problems/HISTOGRA/) | Source "University of Ulm Local Contest 2003"; "Added by: Wanderley Guimarães"; no date shown | Loads. Supports all three. |
| S2 | [Baekjoon 6549](https://www.acmicpc.net/problem/6549) | Listed as University of Ulm Local Contest 2003, Problem H | Loads. Supports it. |
| S3 | [Blog post by Telly, 2010](https://foxwaiting.wordpress.com/2010/07/13/the-largest-rectangle-in-a-histogram/) | Names the "2003/2004 ACM ICPC, University of Ulm Local Contest", Problem H | Loads. Supports it. A blog, so used as a lead only. |
| S4 | [Vandevoorde, "The Maximal Rectangle Problem", Dr. Dobb's Journal, April 1998](https://jacobfilipp.com/DrDobbs/articles/DDJ/1998/9804/9804b/9804b.htm) | Stack solution for the grid version, O(M×N); credits Susan Rodger | Loads (an archived copy of the magazine). Supports it. |
| S5 | [Wikipedia: Largest empty rectangle](https://en.wikipedia.org/wiki/Largest_empty_rectangle) | Naamad, Lee and Hsu first discussed the problem in 1983 (paper in *Discrete Applied Mathematics* 8(3), 1984) | Loads. Supports it. Wikipedia, so used as a lead only. The 1984 paper itself is not checked yet. |

Not used: the original Ulm contest site (redirects away) and its Wayback Machine copy (could not be reached from our research setup).
