# 853. Car Fleet

**LeetCode:** [Car Fleet](https://leetcode.com/problems/car-fleet/) · **Difficulty:** Medium

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | unknown | |
| Earliest source | Not found | none |
| Year first posed | Not found | none |
| Problem creator | Not found | none |
| First solver | Not found | none |
| Algorithm and inventor | Sort cars by position, then walk from the car nearest the target, using a stack of arrival times. No inventor found. | none |
| Years to an efficient solution | Not known | |
| Research result? | unknown | |
| Trace status | missing | |
| Confidence | high (that we found nothing) | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | A monotonic stack: keep only items that could still matter. |
| [84. Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | Same stack family. |

## The story

We found no source for this problem older than LeetCode. Sites that list it tag it as array, sorting and monotonic stack [S1], but none names where it came from.

The idea underneath is the monotonic stack: a stack that stays in order and drops anything that can no longer matter. The [Daily Temperatures page](0739-daily-temperatures.md) traces that idea to research on "all nearest smaller values" from 1993.

## People

No people found.

## What we could not find

- Any source older than LeetCode, including which LeetCode contest first used it.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [doocs LeetCode solutions: 853](https://leetcode.doocs.org/en/lc/853/) | Medium; tags Array, Monotonic Stack, Sorting, Stack; no source or contest named | Loads. Supports it. |

Searched without success: web search for the origin of Car Fleet and the contest it first appeared in.
