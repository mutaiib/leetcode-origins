# 416. Partition Equal Subset Sum

**LeetCode:** [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) · **Difficulty:** Medium

This is the partition problem: can a list be split into two halves with the same sum? It is a special case of the knapsack problem.

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | paper | [S2] |
| Earliest source | G. B. Mathews, "On the partition of numbers", *Proceedings of the London Mathematical Society* 28, 486–490, 1897 | [S2] |
| Year first posed | 1897, as the earliest known work on knapsack-type problems | [S2] |
| Problem creator | Not found | none |
| First solver | Not found | none |
| Algorithm and inventor | A table of reachable sums (dynamic programming). Fast when the numbers are small, slow when they are huge. No inventor found. | [S1] |
| Years to an efficient solution | Never, in general. The problem is NP-complete. | [S1], [S3] |
| Research result? | yes | [S1], [S3] |
| Trace status | partial | |
| Confidence | medium | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [494. Target Sum](https://leetcode.com/problems/target-sum/) | Also a subset-sum table, counting ways instead of yes or no. |
| [322. Coin Change](https://leetcode.com/problems/coin-change/) | The unbounded knapsack: reuse items as often as you like. |

## The story

Knapsack problems are more than a century old. The earliest work Wikipedia cites is an 1897 paper by G. B. Mathews titled "On the partition of numbers" [S2].

In 1972, Richard Karp listed knapsack, in a form close to subset sum, among his 21 NP-complete problems [S3]. That means no fast general method is known. The partition problem is NP-complete too [S1].

There is a catch. When the numbers are small, a table of reachable sums solves it quickly [S1]. That is why LeetCode can ask it. Brian Hayes called partition "the easiest hard problem" in 2002 [S1].

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| G. B. Mathews | Earlier idea | 1897 | Earliest work Wikipedia cites on knapsack-type problems. | [S2] | medium |
| Richard M. Karp | Research contributor | 1972 | Proved knapsack (close to subset sum) NP-complete. | [S3] | high |
| Brian Hayes | Popularizer | 2002 | Called it "the easiest hard problem". | [S1] | high |

## What we could not find

- Who first stated the partition problem in its modern form.
- Who first proved partition itself NP-complete. Karp's list has knapsack, not partition.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Partition problem](https://en.wikipedia.org/wiki/Partition_problem) | NP-complete; pseudo-polynomial table method; "the easiest hard problem" (Hayes 2002) | Loads. Supports all of them. Does not cite Karp. |
| S2 | [Wikipedia: Knapsack problem](https://en.wikipedia.org/wiki/Knapsack_problem) | "Early works dating back to 1897", citing Mathews, *Proc. London Math. Soc.* 28 | Loads. Supports it. Does not say who named the problem. |
| S3 | [Wikipedia: Karp's 21 NP-complete problems](https://en.wikipedia.org/wiki/Karp%27s_21_NP-complete_problems) | Knapsack on Karp's 1972 list, "closer to Subset sum" | Loads. Supports it. Partition is not on the list. |

Not yet checked: Mathews's 1897 paper itself.
