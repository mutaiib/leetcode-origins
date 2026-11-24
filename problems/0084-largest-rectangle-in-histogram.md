# 84. Largest Rectangle in Histogram

**LeetCode:** [link](https://leetcode.com/problems/largest-rectangle-in-histogram/) · **Difficulty:** Hard

## Summary

| Field | Value |
|-------|-------|
| Origin type | contest |
| Earliest source | Problem H, University of Ulm Local Contest 2003 (via [SPOJ HISTOGRA](https://www.spoj.com/problems/HISTOGRA/) and [Baekjoon 6549](https://www.acmicpc.net/problem/6549)) |
| Year first posed | 2003 as a contest problem. A close relative, the maximal rectangle in a 0/1 grid, was in print by 1998. |
| Problem creator | Not found (the Ulm judges wrote it, but we found no record naming the author) |
| First solver | Not found |
| Algorithm and inventor | Stack of unfinished bars, O(n). No single inventor found. A stack method for the grid version was published by David Vandevoorde in 1998. |
| Years to an efficient solution | Not known |
| Research result? | Partly. The idea sits next to published work on the largest empty rectangle (1983 onward) and on nearest smaller values (1993). |
| Trace status | partial |
| Confidence | medium |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Bars of different heights; a stack version looks for the walls on each side. |
| [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | The same stack idea: for each item, find the next one that breaks the pattern. |
| [85. Maximal Rectangle](https://leetcode.com/problems/maximal-rectangle/) | The grid version. Solve it by running this problem once per row. |

## The story

The problem we know today was Problem H at the University of Ulm Local Contest in 2003, a German qualifier for the ACM ICPC. Judge sites such as SPOJ and Baekjoon still list it under that name and source. We could not open the original Ulm pages, because the old contest site now redirects elsewhere.

The idea is older than the contest. In April 1998, David Vandevoorde wrote "The Maximal Rectangle Problem" in Dr. Dobb's Journal. He solved the grid version with a stack in time proportional to the grid size. He said Susan Rodger first showed him the problem in an algorithms course. Research on the largest empty rectangle among points goes back to Naamad, Lee and Hsu in the early 1980s.

## People

| Person | Role | Year | Evidence | Source | Confidence |
|--------|------|------|----------|--------|------------|
| University of Ulm contest judges (names not found) | Problem creator | 2003 | Judge sites list "University of Ulm Local Contest 2003", Problem H, as the source. | [SPOJ](https://www.spoj.com/problems/HISTOGRA/), [Baekjoon](https://www.acmicpc.net/problem/6549) | medium |
| Wanderley Guimarães | Archiver | Not shown | SPOJ credits him with adding the problem. That makes him the archiver, not the creator. | [SPOJ](https://www.spoj.com/problems/HISTOGRA/) | high |
| David Vandevoorde | Earlier idea | 1998 | Published a stack-based solution for the maximal rectangle in a 0/1 grid. | [Dr. Dobb's Journal, April 1998](https://jacobfilipp.com/DrDobbs/articles/DDJ/1998/9804/9804b/9804b.htm) | high |
| Susan Rodger | Earlier idea | Before 1998 | Vandevoorde says she first showed him the grid problem in a course. | [Dr. Dobb's Journal, April 1998](https://jacobfilipp.com/DrDobbs/articles/DDJ/1998/9804/9804b/9804b.htm) | medium |
| A. Naamad, D. T. Lee, W.-L. Hsu | Earlier idea | 1983–1984 | First discussed the largest empty rectangle problem among points. | [Wikipedia: Largest empty rectangle](https://en.wikipedia.org/wiki/Largest_empty_rectangle) | medium |

## What we could not find

- Who wrote the Ulm 2003 problem, and the date of the contest.
- Who first published the O(n) stack solution for the histogram itself.
- When SPOJ added the problem. The page we checked shows no date.
- Any statement of the histogram problem older than 2003.

## Sources

- [SPOJ HISTOGRA](https://www.spoj.com/problems/HISTOGRA/), checked 2026-11-24
- [Baekjoon 6549](https://www.acmicpc.net/problem/6549), checked 2026-11-24
- [Blog post naming the 2003/2004 Ulm contest, Problem H](https://foxwaiting.wordpress.com/2010/07/13/the-largest-rectangle-in-a-histogram/), checked 2026-11-24 (lead only)
- [Vandevoorde, "The Maximal Rectangle Problem", Dr. Dobb's Journal, April 1998](https://jacobfilipp.com/DrDobbs/articles/DDJ/1998/9804/9804b/9804b.htm), checked 2026-11-24
- [Wikipedia: Largest empty rectangle](https://en.wikipedia.org/wiki/Largest_empty_rectangle), checked 2026-11-24 (lead only)
