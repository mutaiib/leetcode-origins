# 11. Container With Most Water

**LeetCode:** [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) · **Difficulty:** Medium

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | unknown | |
| Earliest source | Not found | none |
| Year first posed | Not found | none |
| Problem creator | Not found | none |
| First solver | Not found | none |
| Algorithm and inventor | Two pointers from both ends; always move the shorter wall. No inventor found. | none |
| Years to an efficient solution | Not known | |
| Research result? | unknown | |
| Trace status | missing | |
| Confidence | high (that we found nothing) | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Walls of different heights, often solved with the same two pointers. |
| [167. Two Sum II](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Two pointers moving in from both ends. |

## The story

We found no source for this problem older than LeetCode. Like [Trapping Rain Water](0042-trapping-rain-water.md), it seems to have spread through interviews and coding sites.

The tricky part is proving the method is correct. Why is it safe to move the shorter wall? Because no container that uses the shorter wall can beat the one you just measured: the width only shrinks, and the height can never be more than the short wall. We found no published source for that argument either.

## People

No people found.

## What we could not find

- Any source older than LeetCode.
- Who first described the two-pointer proof.

## Sources

No sources found. A web search for its origin turned up only solution guides.
