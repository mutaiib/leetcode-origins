# 72. Edit Distance

**LeetCode:** [Edit Distance](https://leetcode.com/problems/edit-distance/) · **Difficulty:** Medium

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | paper | [S1] |
| Earliest source | V. I. Levenshtein, "Binary codes capable of correcting deletions, insertions, and reversals", *Doklady Akademii Nauk SSSR* 163(4), 1965 | [S1] |
| Year first posed | 1965 | [S1] |
| Problem creator | Vladimir Levenshtein | [S1] |
| First solver | Not found. Levenshtein defined the measure but did not give the table method. | [S1] |
| Algorithm and inventor | Wagner–Fischer algorithm, O(n·m), 1974 | [S1] |
| Years to an efficient solution | About 9 years to the standard method (1965 to 1974). In 2015, researchers showed a much faster exact method is unlikely. | [S1] |
| Research result? | yes | [S1] |
| Trace status | found | |
| Confidence | high | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [1143. Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | The same table over pairs of prefixes. |

## The story

In 1965, the Soviet mathematician Vladimir Levenshtein defined this distance while studying codes that can fix errors [S1]. An English version appeared in 1966 [S1]. He defined the measure but did not give the table method used today [S1].

That method became standard after Robert Wagner and Michael Fischer's 1974 paper [S1]. Other people found similar methods on their own in the late 1960s and 1970s [S1].

In 2015, Arturs Backurs and Piotr Indyk showed that a much faster exact method would break a widely believed conjecture in complexity theory (SETH) [S1]. So the O(n·m) answer LeetCode expects is close to the best anyone expects to find.

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Vladimir Levenshtein | Problem creator | 1965 | Introduced the edit measure in coding theory. | [S1] | high |
| Robert A. Wagner, Michael J. Fischer | Algorithm inventor | 1974 | Their paper became the standard presentation of the table method. | [S1] | high |
| Arturs Backurs, Piotr Indyk | Research contributor | 2015 | A strongly faster exact method would falsify SETH. | [S1] | high |

## What we could not find

- Who first published the table method before 1974.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Levenshtein distance](https://en.wikipedia.org/wiki/Levenshtein_distance) | Levenshtein 1965 and the 1966 English version; no matrix method in that paper; Wagner and Fischer 1974; independent discoveries; Backurs and Indyk 2015 | Loads. Supports all of them. |

Not yet checked: the 1965 paper and the 2015 paper themselves.
