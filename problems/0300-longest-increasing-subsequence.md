# 300. Longest Increasing Subsequence

**LeetCode:** [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) · **Difficulty:** Medium

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | paper | [S1] |
| Earliest source | C. Schensted, "Longest increasing and decreasing subsequences", *Canadian Journal of Mathematics* 13, 1961 | [S1] |
| Year first posed | 1961 as an algorithm problem. Erdős and Szekeres studied increasing subsequences as a math question in 1935. | [S1] |
| Problem creator | Not found | none |
| First solver | Craige Schensted, 1961 | [S1] |
| Algorithm and inventor | Binary search over the smallest tail of each length, O(n log n). Fredman (1975) credits a version to Donald Knuth. | [S1] |
| Years to an efficient solution | 0. The 1961 paper already gives O(n log n). | [S1] |
| Research result? | yes | [S1] |
| Trace status | found | |
| Confidence | medium | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [1143. Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | Also about subsequences, and also has an O(n²) table answer. |
| [354. Russian Doll Envelopes](https://leetcode.com/problems/russian-doll-envelopes/) | This problem in two dimensions. Sort one side, then run it on the other. |

## The story

In 1935, Paul Erdős and George Szekeres proved that any list of distinct numbers has an increasing or decreasing subsequence of length about √n [S1].

In 1961, Craige Schensted published a paper on longest increasing and decreasing subsequences, and Wikipedia cites it for the O(n log n) bound [S1]. In 1975, Michael Fredman studied the binary-search version and credited it to Donald Knuth [S1].

The problem kept mathematicians busy for decades. In 1999, Baik, Deift and Johansson found the exact pattern its length follows for random lists [S1].

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Paul Erdős, George Szekeres | Earlier idea | 1935 | Proved that long increasing or decreasing subsequences always exist. | [S1] | high |
| Craige Schensted | First solver | 1961 | Cited for the O(n log n) bound. | [S1] | medium |
| Michael Fredman | Research contributor | 1975 | Analyzed the binary-search version. | [S1] | high |
| Donald Knuth | Algorithm inventor | Before 1975 | Fredman credits him with a version of the binary-search method. | [S1] | medium |
| Jinho Baik, Percy Deift, Kurt Johansson | Research contributor | 1999 | Found the distribution of the length for random lists. | [S1] | high |

## What we could not find

- Who first asked for an algorithm, as opposed to a math proof.
- Who named the "patience sorting" method.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Longest increasing subsequence](https://en.wikipedia.org/wiki/Longest_increasing_subsequence) | Erdős and Szekeres 1935; Schensted 1961 cited for O(n log n); Fredman 1975 crediting Knuth; Baik, Deift and Johansson 1999 | Loads. Supports all of them. Does not attribute patience sorting. |

Not yet checked: the 1961 and 1975 papers themselves.
