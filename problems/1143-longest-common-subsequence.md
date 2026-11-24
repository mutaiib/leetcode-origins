# 1143. Longest Common Subsequence

**LeetCode:** [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) · **Difficulty:** Medium

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | paper | [S1] |
| Earliest source | Wagner and Fischer, "The string-to-string correction problem", *Journal of the ACM* 21(1), 1974 | [S1] |
| Year first posed | Not found. Methods like this were developed in several fields in the late 1960s and 1970s. | [S2] |
| Problem creator | Not found | none |
| First solver | Not found. Wagner and Fischer's 1974 paper is the standard reference. | [S1], [S2] |
| Algorithm and inventor | A table of answers for every pair of prefixes (dynamic programming), O(n·m). Credited to Robert Wagner and Michael Fischer. | [S1] |
| Years to an efficient solution | Not known | |
| Research result? | yes | [S1] |
| Trace status | partial | |
| Confidence | medium | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [72. Edit Distance](https://leetcode.com/problems/edit-distance/) | The same table over pairs of prefixes, from the same 1974 paper. |
| [300. Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | Also about subsequences, but of one list. |

## The story

The table method for this problem is usually credited to Robert Wagner and Michael Fischer's 1974 paper [S1]. Wikipedia notes that similar methods appeared on their own in several fields in the late 1960s and 1970s [S2].

Researchers kept improving on it. In 1975, Dan Hirschberg showed how to find the answer using far less memory [S1]. In 1978, David Maier proved that the version with many input strings is NP-hard, meaning no fast method is expected [S1].

This problem is also behind `diff`, the tool that shows the changes between two files.

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Robert A. Wagner, Michael J. Fischer | Algorithm inventor | 1974 | Introduced the classic dynamic programming approach. | [S1] | medium |
| Dan Hirschberg | Research contributor | 1975 | Same time, linear memory. | [S1] | high |
| Václav Chvátal, David Sankoff | Research contributor | 1975 | Began the study of LCS length for random strings. | [S1] | high |
| David Maier | Research contributor | 1978 | Proved the many-strings version is NP-hard. | [S1] | high |

## What we could not find

- Who first stated the problem.
- A source for the link to `diff`. That point is general knowledge and not sourced here.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Longest common subsequence](https://en.wikipedia.org/wiki/Longest_common_subsequence) | Wagner and Fischer 1974; Hirschberg 1975; Chvátal and Sankoff 1975; Maier 1978 | Loads. Supports all of them. Does not say who first studied the problem. |
| S2 | [Wikipedia: Levenshtein distance](https://en.wikipedia.org/wiki/Levenshtein_distance) | Methods developed on their own in several fields in the late 1960s and 1970s | Loads. Supports it. |

Not reachable from our research setup: the ACM page for the 1974 paper.
