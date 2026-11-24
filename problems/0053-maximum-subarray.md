# 53. Maximum Subarray

**LeetCode:** [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) · **Difficulty:** Medium

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | paper (research problem, written up in a column) | [S1], [S2] |
| Earliest source | Jon Bentley, "Programming Pearls: Algorithm Design Techniques", *Communications of the ACM* 27(9), 1984 | [S1] |
| Year first posed | 1977 | [S2] |
| Problem creator | Ulf Grenander, Brown University | [S1], [S2] |
| First solver | Ulf Grenander, O(n²) | [S1] |
| Algorithm and inventor | Kadane's algorithm, O(n), by Jay Kadane | [S1], [S2] |
| Years to an efficient solution | Under a few years. Shamos found O(n log n) overnight; Kadane found O(n) soon after. The exact year is not in our sources. | [S1], [S2] |
| Research result? | yes | [S1], [S2] |
| Trace status | found | |
| Confidence | high | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [152. Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | Same one-pass idea, but you also track the smallest product. |
| [121. Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | The same scan, applied to daily price changes. |

## The story

In 1977, Ulf Grenander of Brown University was working on finding patterns in digital images [S1] [S2]. He wanted the rectangle of pixels with the largest total. That was too slow, so he simplified it to one row of numbers and found an O(n²) method [S1].

Grenander described the problem to Michael Shamos, who designed an O(n log n) divide-and-conquer method overnight [S2]. Shamos and Jon Bentley thought it was "probably the best possible" [S2]. Then Shamos presented the problem at a Carnegie Mellon seminar. The statistician Jay Kadane, who was in the audience, designed the O(n) method "within a minute" [S2]. In 1982, David Gries derived the same method a different way [S1].

Bentley told the story in his "Programming Pearls" column in 1984 [S1]. So the answer LeetCode expects beat what two experts thought was the limit.

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Ulf Grenander | Problem creator | 1977 | Proposed the problem as a simpler version of an image problem; gave O(n²). | [S1], [S2] | high |
| Michael Shamos | Research contributor | 1977 | Designed an O(n log n) method overnight. | [S1], [S2] | high |
| Jay Kadane | Algorithm inventor | Late 1970s | Designed the O(n) method within a minute at a CMU seminar. | [S1], [S2] | high |
| David Gries | Research contributor | 1982 | Derived the same O(n) method from first principles. | [S1] | high |
| Jon Bentley | Popularizer | 1984 | Told the story in *Programming Pearls*. | [S1], [S2] | high |

## What we could not find

- The exact year of the CMU seminar where Kadane found the O(n) method.
- A copy of Bentley's original 1984 column. We relied on a direct quote from his book, reproduced in [S2].

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Maximum subarray problem](https://en.wikipedia.org/wiki/Maximum_subarray_problem) | Grenander 1977 and O(n²); Shamos O(n log n); Kadane O(n) at CMU; Gries 1982; cites Bentley, CACM 27(9), 1984 | Loads. Supports all of them. |
| S2 | [Shin-Cheng Mu, "The Maximum Segment Sum Problem: Its Origin, and a Derivation", 2010](https://scm.iis.sinica.edu.tw/home/2010/maximum-segment-sum-origin-and-derivation/) | Quotes Bentley's *Programming Pearls*: Grenander told Shamos in 1977; "probably the best possible"; Kadane "within a minute" | Loads. Supports all of them. |

Not reachable from our research setup: the ACM page for Bentley's 1984 column.
