# 739. Daily Temperatures

**LeetCode:** [link](https://leetcode.com/problems/daily-temperatures/) · **Difficulty:** Medium

## Summary

| Field | Value |
|-------|-------|
| Origin type | folklore |
| Earliest source | The story about temperatures looks like LeetCode's own. The task underneath it, "find the next larger value", is a version of the all nearest smaller values problem, named by Berkman, Schieber and Vishkin in 1993 ([Wikipedia](https://en.wikipedia.org/wiki/All_nearest_smaller_values)). |
| Year first posed | Not found for the temperature version. 1993 for the named general problem. |
| Problem creator | Not found |
| First solver | Not found |
| Algorithm and inventor | Monotonic stack, O(n). No single inventor. Wikipedia links it to a stack-sorting algorithm in Knuth's *The Art of Computer Programming*, Vol. 1 (1968). |
| Years to an efficient solution | Not known |
| Research result? | Partly. The general problem was studied in parallel computing research in 1993. |
| Trace status | partial |
| Confidence | medium |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [84. Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | The same stack: keep items that are still waiting for a larger or smaller neighbor. |
| [496. Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) | The same task without the temperature story. |

## The story

The general task is: for each number in a list, find the nearest later number that is bigger. Computer scientists call this "all nearest smaller values" (or larger values, which is the same idea flipped).

Omer Berkman, Baruch Schieber and Uzi Vishkin named the problem in a 1993 paper. They used it as a building block for fast parallel algorithms. The simple one-pass stack method was already known by then. Wikipedia says it is closely related to an algorithm in Knuth's 1968 textbook for sorting with a stack. We found no single person who invented it.

## People

| Person | Role | Year | Evidence | Source | Confidence |
|--------|------|------|----------|--------|------------|
| Omer Berkman, Baruch Schieber, Uzi Vishkin | Earlier idea | 1993 | Named all nearest smaller values and used it in parallel algorithms (*Journal of Algorithms* 14(3)). | [Wikipedia](https://en.wikipedia.org/wiki/All_nearest_smaller_values) | medium |
| Donald Knuth | Earlier idea | 1968 | Wikipedia says the stack method is closely related to his algorithm for sorting with a stack. | [Wikipedia](https://en.wikipedia.org/wiki/All_nearest_smaller_values) | low |

## What we could not find

- Who wrote the temperature version, and when it reached LeetCode.
- Who first published the one-pass stack method.

## Sources

- [Wikipedia: All nearest smaller values](https://en.wikipedia.org/wiki/All_nearest_smaller_values), checked 2026-11-24 (lead only; the original 1993 paper is next to check)
