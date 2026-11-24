# 1. Two Sum

**LeetCode:** [Two Sum](https://leetcode.com/problems/two-sum/) · **Difficulty:** Easy

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | unknown | |
| Earliest source | Not found | none |
| Year first posed | Not found | none |
| Problem creator | Not found | none |
| First solver | Not found | none |
| Algorithm and inventor | One pass with a hash map: for each number, check whether its partner is already stored. Hashing traces to Hans Peter Luhn's IBM memo of January 1953. | [S1] |
| Years to an efficient solution | Not known | |
| Research result? | No for the exercise. The hash table it relies on is a 1950s invention. | [S1] |
| Trace status | missing | |
| Confidence | high (that we found nothing) | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [167. Two Sum II](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Same question on a sorted list, solved with two pointers instead of a hash map. |
| [15. 3Sum](https://leetcode.com/problems/3sum/) | Three numbers instead of two. That version is a famous research problem. |

## The story

Two Sum is LeetCode's first problem, but we found no source for it older than the coding sites. Search results are all solution guides.

The closest root is the tool it uses. A hash map finds a stored value in constant time on average. In January 1953, Hans Peter Luhn wrote an internal IBM memo that used hashing with chaining [S1]. Around the same time, an IBM team that included Gene Amdahl and Arthur Samuel used hashing in an assembler for the IBM 701 [S1].

So this "easy" problem is easy only because of an idea that took computer scientists real work in the 1950s. Its three-number cousin, [3Sum](0015-3sum.md), is still a research topic.

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Hans Peter Luhn | Earlier idea | 1953 | Internal IBM memo using hashing with chaining. | [S1] | high |
| Gene Amdahl, Elaine M. McGraw, Nathaniel Rochester, Arthur Samuel | Earlier idea | 1950s | Implemented hashing for the IBM 701 assembler. | [S1] | medium |

## What we could not find

- Any source for the Two Sum exercise older than LeetCode.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) | Luhn's January 1953 IBM memo with chaining; IBM 701 assembler team | Loads. Supports both. Gives no exact year for the 701 work. |

Searched without success: general web search for the origin of Two Sum.
