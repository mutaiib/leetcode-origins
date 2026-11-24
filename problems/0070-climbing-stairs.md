# 70. Climbing Stairs

**LeetCode:** [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) · **Difficulty:** Easy

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | book (ancient Indian prosody) | [S1] |
| Earliest source | Pingala's work on poetic meter, c. 450–200 BC | [S1] |
| Year first posed | c. 450–200 BC | [S1] |
| Problem creator | Pingala | [S1] |
| First solver | Virahanka (c. 700 AD) and Hemachandra (c. 1150) described the numbers. | [S1] |
| Algorithm and inventor | Each count is the sum of the two before it (the Fibonacci rule) | [S1] |
| Years to an efficient solution | Not applicable | |
| Research result? | yes | [S1] |
| Trace status | found | |
| Confidence | medium | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [746. Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/) | The same steps, adding up costs instead of counting ways. |
| [322. Coin Change](https://leetcode.com/problems/coin-change/) | Counting ways to reach a total from fixed step sizes. |

## The story

This may be the oldest problem in the repo. In ancient India, Pingala studied poetic meter. He counted the ways to fill a line of a given length with short syllables (length 1) and long syllables (length 2) [S1]. That is exactly this problem: steps of 1 or 2 that add up to n [S1].

The counts are the Fibonacci numbers. Indian scholars Virahanka and Hemachandra described them centuries before Europe [S1]. Leonardo of Pisa, known as Fibonacci, brought them to Europe in his 1202 book *Liber Abaci*, using a puzzle about rabbits [S1]. The name "Fibonacci sequence" came later, from Édouard Lucas in the 19th century [S1].

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Pingala | Problem creator | c. 450–200 BC | Counted arrangements of short and long syllables. | [S1] | medium |
| Virahanka | First solver | c. 700 AD | Described the numbers (known through Gopala). | [S1] | medium |
| Hemachandra | Research contributor | c. 1150 | Described the same numbers. | [S1] | medium |
| Leonardo of Pisa (Fibonacci) | Popularizer | 1202 | *Liber Abaci*, rabbit problem. | [S1] | high |
| Édouard Lucas | Popularizer (named it) | 19th century | Gave the sequence its name. | [S1] | high |

## What we could not find

- Who first framed it as a staircase.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Fibonacci sequence](https://en.wikipedia.org/wiki/Fibonacci_sequence) | Pingala and syllable counting; equivalent to climbing stairs with steps of 1 and 2; Virahanka, Gopala, Hemachandra; *Liber Abaci* 1202; Lucas named it | Loads. Supports all of them. |
