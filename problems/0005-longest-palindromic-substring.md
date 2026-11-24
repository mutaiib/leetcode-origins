# 5. Longest Palindromic Substring

**LeetCode:** [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) · **Difficulty:** Medium

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | paper | [S1] |
| Earliest source | Glenn Manacher, "A new linear-time 'on-line' algorithm for finding the smallest initial palindrome of a string", *Journal of the ACM* 22(3), 346–351, 1975 | [S1] |
| Year first posed | Not found. 1975 is the earliest source we found. | [S1] |
| Problem creator | Not found | none |
| First solver | Not found. Manacher's 1975 algorithm was for palindromes at the start of a string; it was later shown to find them anywhere. | [S1] |
| Algorithm and inventor | Manacher's algorithm, O(n). The "expand around each center" method LeetCode usually expects is O(n²). | [S1] |
| Years to an efficient solution | Not known | |
| Research result? | yes | [S1] |
| Trace status | partial | |
| Confidence | medium | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [647. Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/) | Same centers, counting every palindrome instead of the longest. |

## The story

In 1975, Glenn Manacher published a linear-time algorithm in the *Journal of the ACM* [S1]. His paper was about finding palindromes at the start of a string [S1]. Later work showed the same method finds every maximal palindrome anywhere in the string, which solves this problem in O(n) [S1].

Other researchers kept working on it. Johan Jeuring derived another solution in 1994, and Apostolico, Breslauer and Galil gave a parallel version in 1995 [S1].

Most people solve this problem in O(n²) by expanding around each center. The O(n) answer is a 1975 research paper.

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Glenn Manacher | Algorithm inventor | 1975 | Linear-time algorithm for palindromes at the start of a string. | [S1] | high |
| Johan Jeuring | Research contributor | 1994 | Another derivation of a solution. | [S1] | high |
| Alberto Apostolico, Dany Breslauer, Zvi Galil | Research contributor | 1995 | Parallel detection of all palindromes. | [S1] | high |

## What we could not find

- Who first asked for the longest palindromic substring.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Longest palindromic substring](https://en.wikipedia.org/wiki/Longest_palindromic_substring) | Manacher 1975 title and journal; palindromes at the start of the string; finds all maximal palindromes; Jeuring 1994; Apostolico, Breslauer and Galil 1995 | Loads. Supports all of them. |
