# 238. Product of Array Except Self

**LeetCode:** [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) · **Difficulty:** Medium

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | unknown | |
| Earliest source | Not found | none |
| Year first posed | Not found | none |
| Problem creator | Not found | none |
| First solver | Not found | none |
| Algorithm and inventor | Prefix products from the left times prefix products from the right. Prefix sums (also called scans) are a studied technique, with parallel versions from 1962 onward. | [S1] |
| Years to an efficient solution | Not known | |
| Research result? | Partly. The scan technique is studied in research; the exercise is not. | [S1] |
| Trace status | missing | |
| Confidence | high (that we found nothing) | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | One pass from the left and one from the right, then combine. |

## The story

We found no source for this exercise older than LeetCode. The "no division" rule makes it a puzzle about prefix products.

A running total from the left is called a prefix sum, or scan. Multiplication works the same way, giving prefix products [S1]. Scans are a real research topic. Yuri Ofman published a parallel prefix method in 1962, and W. Daniel Hillis and Guy Steele presented another in 1986 [S1]. Guy Blelloch built a model of parallel computing around them in 1990 [S1].

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Yuri Ofman | Earlier idea | 1962 | Cited for the work-efficient parallel prefix algorithm. | [S1] | medium |
| W. Daniel Hillis, Guy L. Steele Jr. | Research contributor | 1986 | Presented a parallel prefix sum algorithm. | [S1] | high |
| Guy Blelloch | Research contributor | 1990 | Used prefix operations to formalize data-parallel computing. | [S1] | high |

## What we could not find

- Any source for the exercise older than LeetCode.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Prefix sum](https://en.wikipedia.org/wiki/Prefix_sum) | Prefix products; Ofman 1962; Hillis and Steele 1986; Blelloch 1990 | Loads. Supports all of them. |
