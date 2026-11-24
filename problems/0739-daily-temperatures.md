# 739. Daily Temperatures

**LeetCode:** [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) · **Difficulty:** Medium

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | folklore | |
| Earliest source | For the task underneath it: Berkman, Schieber and Vishkin, *Journal of Algorithms* 14(3), 1993 | [S1], [S2] |
| Year first posed | Not found for the temperature version. 1993 for the general problem in print. | [S1], [S2] |
| Problem creator | Not found | none |
| First solver | Not found | none |
| Algorithm and inventor | A stack that only holds falling values, O(n). No inventor found. | [S1] |
| Years to an efficient solution | Not known | none |
| Research result? | Partly. The general problem was studied in 1993 research on parallel computing. | [S1], [S2] |
| Trace status | partial | |
| Confidence | medium | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [84. Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | The same stack: keep the items that are still waiting for a bigger or smaller neighbor. |
| [496. Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) | The same task, without the temperature story. |

## The story

Underneath the story, the task is: for each number in a list, find the nearest later number that is bigger. Researchers call this "all nearest smaller values". The "bigger" version is the same idea, flipped.

In 1993, Omer Berkman, Baruch Schieber and Uzi Vishkin published a paper built on this problem [S2]. Wikipedia says they were the first to see it as a useful building block for parallel algorithms [S1]. The simple one-pass stack method is older. Wikipedia says it is closely related to a stack-sorting algorithm in Donald Knuth's 1968 book *The Art of Computer Programming* [S1].

We found no source for the temperature version itself. It may have been written for LeetCode, but we have not confirmed that.

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Omer Berkman, Baruch Schieber, Uzi Vishkin | Earlier idea | 1993 | Paper "Optimal doubly logarithmic parallel algorithms based on finding all nearest smaller values". First to use the problem as a building block for parallel algorithms. | [S1], [S2] | medium |
| Donald Knuth | Earlier idea | 1968 | Wikipedia says the stack method is closely related to his algorithm for sorting with a stack. | [S1] | low |

## What we could not find

- Who wrote the temperature version, and when it reached LeetCode.
- Who first published the one-pass stack method.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: All nearest smaller values](https://en.wikipedia.org/wiki/All_nearest_smaller_values) | Berkman, Schieber and Vishkin first used it as a parallel building block; link to Knuth 1968 | Loads. Supports both. Wikipedia, so treated as a lead. |
| S2 | [UMIACS publication record](https://umiacs.umd.edu/node/18068) | Title, authors, *Journal of Algorithms* 14(3), 344–370, 1993 | Loads. Supports it. |

Not yet checked: the 1993 paper itself, and page 198 of Knuth's book.
