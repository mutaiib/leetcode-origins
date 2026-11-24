# 217. Contains Duplicate

**LeetCode:** [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) · **Difficulty:** Easy

In research this is called the element distinctness problem: are all items in a list different?

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | paper | [S1] |
| Earliest source | Not found for the problem itself. The key result is Michael Ben-Or, "Lower bounds for algebraic computation trees", STOC 1983. | [S1] |
| Year first posed | Not found | none |
| Problem creator | Not found | none |
| First solver | Not found | none |
| Algorithm and inventor | Sort and compare neighbors, O(n log n); or a hash set, O(n) expected | [S1] |
| Years to an efficient solution | Not known | |
| Research result? | yes | [S1] |
| Trace status | partial | |
| Confidence | medium | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [1. Two Sum](https://leetcode.com/problems/two-sum/) | Same hash set idea, looking for a partner instead of a copy. |
| [128. Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | A hash set used to check membership fast. |

## The story

This "easy" problem has a real result behind it. If you can only compare items with each other, any method needs about n log n comparisons [S1]. Michael Ben-Or's 1983 work on algebraic computation trees is the source cited for this lower bound [S1]. So sorting is the best you can do in that model.

A hash set gets around the limit. It does not compare items with each other. It puts each item in a bucket and only checks items in the same bucket, which runs in linear expected time [S1]. That is why the hash set answer beats sorting.

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Michael Ben-Or | Research contributor | 1983 | Lower bound for algebraic computation trees, cited for the n log n bound. | [S1] | medium |
| Hans Peter Luhn | Earlier idea | 1953 | IBM memo on hashing, the basis of the hash set answer. | [S2] | high |

## What we could not find

- Who first stated element distinctness as a problem.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Element distinctness problem](https://en.wikipedia.org/wiki/Element_distinctness_problem) | Definition; n log n lower bound for comparison models; Ben-Or 1983; hashing in linear expected time | Loads. Supports all of them. |
| S2 | [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) | Luhn's 1953 IBM memo | Loads. Supports it. |
