# 49. Group Anagrams

**LeetCode:** [Group Anagrams](https://leetcode.com/problems/group-anagrams/) · **Difficulty:** Medium

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | folklore (word play) | [S1] |
| Earliest source | Not found for the exercise. Anagrams themselves are ancient. | [S1] |
| Year first posed | Not found | none |
| Problem creator | Not found | none |
| First solver | Not found | none |
| Algorithm and inventor | Give each word a key (its sorted letters, or its letter counts) and group words by key in a hash map. Hashing traces to Luhn, 1953. | [S2] |
| Years to an efficient solution | Not applicable | |
| Research result? | no | |
| Trace status | missing | |
| Confidence | high (that we found nothing) | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [242. Valid Anagram](https://leetcode.com/problems/valid-anagram/) | The same check for two words. Here it becomes a key. |
| [1. Two Sum](https://leetcode.com/problems/two-sum/) | A hash map that finds a match in one pass. |

## The story

We found no source for this exercise. It combines two old ideas.

The first is the anagram, which goes back to ancient word play. The [Valid Anagram page](0242-valid-anagram.md) covers that history [S1]. The second is the hash map, which groups words with the same key quickly. Hans Peter Luhn described hashing in an IBM memo in January 1953 [S2].

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Hans Peter Luhn | Earlier idea | 1953 | IBM memo using hashing with chaining. | [S2] | high |

## What we could not find

- Any source for the exercise older than LeetCode.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Anagram](https://en.wikipedia.org/wiki/Anagram) | Anagrams date back at least to the 3rd century BC | Loads. Supports it. |
| S2 | [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) | Luhn's January 1953 IBM memo | Loads. Supports it. |
