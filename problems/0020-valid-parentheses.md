# 20. Valid Parentheses

**LeetCode:** [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) · **Difficulty:** Easy

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | folklore | |
| Earliest source | Not found for the exercise itself. The math idea is the Dyck language, named after Walther von Dyck. | [S1] |
| Year first posed | Not found | none |
| Problem creator | Not found | none |
| First solver | Not found | none |
| Algorithm and inventor | Push each opening bracket. On each closing bracket, the top of the stack must match. The stack idea goes back to Samelson and Bauer's work on translating formulas (1955–1959). | [S1], [S2], [S3] |
| Years to an efficient solution | Not applicable | |
| Research result? | Partly. The stack was invented for exactly this kind of nesting. | [S2], [S3] |
| Trace status | partial | |
| Confidence | medium | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [150. Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | A stack that holds what is still waiting to be finished. |
| [224. Basic Calculator](https://leetcode.com/problems/basic-calculator/) | Brackets inside math. You need the same matching to evaluate them. |

## The story

Mathematicians call a string of correctly matched brackets a Dyck word. The name honors the mathematician Walther von Dyck [S1]. With one kind of bracket, a counter is enough. With several kinds, you need a stack: push each opening bracket and check each closing one against the top [S1].

That stack method has a real history. Klaus Samelson and Friedrich L. Bauer worked on how computers could translate formulas full of brackets. Wikipedia says they named their stack *Operationskeller* in 1955 [S2]. They published "Sequential Formula Translation" in German in 1959 and in English in 1960 [S3]. Their work "led to bracketed structures" in programming languages [S3].

We found no source for the bracket-checking exercise itself. It is a standard teaching example.

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Walther von Dyck | Earlier idea | Not found | The Dyck language of balanced brackets is named after him. | [S1] | high |
| Klaus Samelson, Friedrich L. Bauer | Algorithm inventor | 1955–1960 | Stack-based formula translation; *Operationskeller* in 1955; paper in 1959 (German) and 1960 (English). | [S2], [S3] | medium |

## What we could not find

- Who first set bracket matching as a programming exercise.
- Why the Dyck language carries von Dyck's name, and the year.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Dyck language](https://en.wikipedia.org/wiki/Dyck_language) | Named after Walther von Dyck; balanced brackets; stack check for several bracket types | Loads. Supports all three. |
| S2 | [Wikipedia: Reverse Polish notation](https://en.wikipedia.org/wiki/Reverse_Polish_notation) | Samelson and Bauer, "inventors of the stack principle", *Operationskeller*, 1955 | Loads. Supports it. |
| S3 | [Wikipedia: Klaus Samelson](https://en.wikipedia.org/wiki/Klaus_Samelson) | 1959 German paper, 1960 CACM paper, 1983 reprint; "led to bracketed structures" | Loads. Supports it. Does not mention the 1955 stack name. |

Not yet checked: the 1959 and 1960 papers themselves. The dblp record was blocked from our research setup.
