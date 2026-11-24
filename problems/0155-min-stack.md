# 155. Min Stack

**LeetCode:** [Min Stack](https://leetcode.com/problems/min-stack/) · **Difficulty:** Medium

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | unknown | |
| Earliest source | Not found for the exercise. The stack itself traces to Samelson and Bauer (1955) and, independently, Hamblin (1954). | [S1] |
| Year first posed | Not found | none |
| Problem creator | Not found | none |
| First solver | Not found | none |
| Algorithm and inventor | Store, next to each value, the smallest value at or below it. No inventor found. | none |
| Years to an efficient solution | Not known | |
| Research result? | No for the exercise. The stack is a 1950s invention. | [S1] |
| Trace status | missing | |
| Confidence | high (that we found nothing) | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [20. Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | A stack that remembers what is still open. |
| [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | A stack that keeps extra order information. |

## The story

We found no source for the min-stack exercise older than LeetCode.

The stack itself has a clear history. In 1946, Alan Turing used the words "bury" and "unbury" for calling and returning from subroutines [S1]. In 1955, Klaus Samelson and Friedrich L. Bauer proposed a stack they called *Operationskeller*, and they filed a patent in 1957 [S1]. Charles Hamblin developed similar ideas on his own in 1954, and Wilhelm Kämmerer did the same in 1958 [S1].

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Alan Turing | Earlier idea | 1946 | Used "bury" and "unbury" for subroutine calls. | [S1] | high |
| Klaus Samelson, Friedrich L. Bauer | Earlier idea | 1955 | Proposed the *Operationskeller* stack; patent filed 1957. | [S1] | high |
| Charles L. Hamblin | Earlier idea | 1954 | Developed similar ideas independently. | [S1] | high |
| Wilhelm Kämmerer | Earlier idea | 1958 | Developed a similar structure independently. | [S1] | high |

## What we could not find

- Any source for the min-stack exercise older than LeetCode.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Stack (abstract data type)](https://en.wikipedia.org/wiki/Stack_(abstract_data_type)) | Turing 1946; Samelson and Bauer 1955 and the 1957 patent; Hamblin 1954; Kämmerer 1958 | Loads. Supports all of them. |
