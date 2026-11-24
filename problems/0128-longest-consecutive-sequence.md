# 128. Longest Consecutive Sequence

**LeetCode:** [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) · **Difficulty:** Medium

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | unknown | |
| Earliest source | Not found | none |
| Year first posed | Not found | none |
| Problem creator | Not found | none |
| First solver | Not found | none |
| Algorithm and inventor | Put every number in a hash set. Start counting only from numbers whose predecessor is missing. O(n) expected. No inventor found. | none |
| Years to an efficient solution | Not known | |
| Research result? | unknown | |
| Trace status | missing | |
| Confidence | high (that we found nothing) | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [217. Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | A hash set beats sorting. Sorting would cost O(n log n). |

## The story

We found no source for this problem older than LeetCode.

What makes it interesting is the O(n) requirement. Sorting solves it easily, but sorting by comparing items costs about n log n, as the [Contains Duplicate page](0217-contains-duplicate.md) explains. The hash set trick avoids that by never comparing items with each other. The hash table itself traces to Hans Peter Luhn's IBM memo of 1953 [S1].

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Hans Peter Luhn | Earlier idea | 1953 | IBM memo on hashing with chaining. | [S1] | high |

## What we could not find

- Any source for the exercise older than LeetCode.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) | Luhn's January 1953 IBM memo | Loads. Supports it. |
