# 150. Evaluate Reverse Polish Notation

**LeetCode:** [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) · **Difficulty:** Medium

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | paper | [S1], [S3] |
| Earliest source | Burks, Warren and Wright, "An analysis of a logical machine using parenthesis-free notation", *Mathematical Tables and Other Aids to Computation* 8 (1954) 53–57 | [S3] |
| Year first posed | 1954 for the reverse (postfix) form. Łukasiewicz's original prefix form dates to 1924. | [S1], [S2] |
| Problem creator | Arthur Burks, Don Warren and Jesse Wright proposed the reverse form. | [S1], [S3] |
| First solver | Not found | none |
| Algorithm and inventor | Push numbers on a stack. On each operator, pop two, apply it, push the result. The stack idea is credited to Klaus Samelson and Friedrich L. Bauer (1955). | [S1] |
| Years to an efficient solution | Not applicable. The stack method was the point of the notation. | [S1] |
| Research result? | yes | [S1], [S3] |
| Trace status | found | |
| Confidence | high | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [224. Basic Calculator](https://leetcode.com/problems/basic-calculator/) | Evaluating normal math with brackets. Converting it to reverse Polish first is one way to solve it. |
| [20. Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | A stack that remembers what is still open. |

## The story

In 1924, the Polish logician Jan Łukasiewicz came up with a way to write logic without brackets. He put each operator before its inputs [S2]. This became known as Polish notation.

In 1954, Arthur Burks, Don Warren and Jesse Wright proposed putting the operator after its inputs instead [S1] [S3]. This is reverse Polish notation, the format this problem uses. Charles Hamblin extended the idea in the mid-1950s [S1].

A stack is what makes the notation easy to evaluate. Klaus Samelson and Friedrich L. Bauer, whom Wikipedia calls "the inventors of the stack principle", named their stack *Operationskeller* in 1955 [S1]. Bauer and Edsger Dijkstra later reinvented the reverse Polish scheme on their own in the early 1960s [S1]. Hewlett-Packard calculators made it popular decades later.

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Jan Łukasiewicz | Earlier idea | 1924 | Invented parenthesis-free (prefix) notation. In 1931 he wrote that he had the idea in 1924. | [S2] | high |
| Arthur W. Burks, Don W. Warren, Jesse B. Wright | Problem creator | 1954 | Proposed the reverse (postfix) form in a 1954 paper. | [S1], [S3] | high |
| Charles L. Hamblin | Research contributor | Mid-1950s | Extended the notation and its algorithms. | [S1] | medium |
| Klaus Samelson, Friedrich L. Bauer | Algorithm inventor | 1955 | Credited as inventors of the stack principle (*Operationskeller*). | [S1] | medium |
| Edsger W. Dijkstra | Research contributor | Early 1960s | Reinvented the scheme with Bauer; also known for the shunting-yard method that converts normal math into postfix. | [S1] | medium |

## What we could not find

- Who first wrote down the exact evaluate-with-a-stack steps.
- The text of the 1954 paper. We confirmed its title, authors and journal, but not its contents.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Reverse Polish notation](https://en.wikipedia.org/wiki/Reverse_Polish_notation) | Burks, Warren and Wright 1954; Hamblin mid-1950s; Samelson and Bauer stack, 1955; Bauer and Dijkstra early 1960s | Loads. Supports all of them. Wikipedia, so used for people and dates the other sources do not cover. |
| S2 | [Wikipedia: Polish notation](https://en.wikipedia.org/wiki/Polish_notation) | Łukasiewicz, 1924, quoting his 1931 paper | Loads. Supports it. |
| S3 | [AMS: Burks, Warren and Wright, *Math. Comp.* 8 (1954)](https://www.ams.org/mcom/1954-08-046/S0025-5718-1954-0061484-4/) | Title, authors, journal, volume 8, 1954, pages 53–57 | Loads. Supports it. The page shows no abstract. |

The LeetCode page did not load from our research setup. The Hewlett-Packard point is general knowledge and not sourced here.
