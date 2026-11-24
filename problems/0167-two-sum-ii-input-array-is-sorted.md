# 167. Two Sum II – Input Array Is Sorted

**LeetCode:** [Two Sum II – Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) · **Difficulty:** Medium

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | folklore | |
| Earliest source | Not found for the exercise. The same step appears inside the O(n²) method for 3SUM described by Gajentaan and Overmars in 1995. | [S1] |
| Year first posed | Not found | none |
| Problem creator | Not found | none |
| First solver | Not found | none |
| Algorithm and inventor | Two pointers, one at each end, moving inward. No inventor found. | none |
| Years to an efficient solution | Not known | |
| Research result? | Partly. The step is the inner loop of the classic 3SUM method. | [S1] |
| Trace status | partial | |
| Confidence | medium | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [1. Two Sum](https://leetcode.com/problems/two-sum/) | Same question on an unsorted list, solved with a hash map. |
| [15. 3Sum](https://leetcode.com/problems/3sum/) | 3Sum runs this exact step once for each number. |
| [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Two pointers moving in from both ends. |

## The story

We found no source for this exercise. Its interest is where it shows up. In 1995, Anka Gajentaan and Mark Overmars described the best known method for 3SUM [S1]. It sorts the numbers, then for each number checks in linear time whether a matching pair exists [S1]. That linear check is this problem.

So if you have solved Two Sum II, you have solved the inner loop of an algorithm that researchers could not beat for about 19 years. See the [3Sum page](0015-3sum.md).

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Anka Gajentaan, Mark H. Overmars | Earlier idea | 1995 | Described sorting, then a linear check per element, as the best known 3SUM method. | [S1] | medium |

## What we could not find

- Who first wrote the sorted two-sum exercise, or the two-pointer method.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Gajentaan and Overmars, 1995 (PDF)](https://people.csail.mit.edu/virgi/6.1420/papers/gajovermars.pdf) | Best known 3SUM method: sort, then for each element a linear-time check | Loads. Supports it. The paper describes the check as comparing two sorted sets, which is the same idea as two pointers. |
