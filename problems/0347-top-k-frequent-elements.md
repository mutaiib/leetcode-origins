# 347. Top K Frequent Elements

**LeetCode:** [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) · **Difficulty:** Medium

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | folklore | |
| Earliest source | Not found for the exercise. The selection step traces to C. A. R. Hoare, "Algorithm 65: Find", *Communications of the ACM* 4(7), 1961. | [S1] |
| Year first posed | Not found | none |
| Problem creator | Not found | none |
| First solver | Not found | none |
| Algorithm and inventor | Count with a hash map, then pick the top k with a heap, buckets, or quickselect. Quickselect is Hoare's (1961). | [S1] |
| Years to an efficient solution | Not known | |
| Research result? | Partly. The selection step is a published 1961 algorithm. | [S1] |
| Trace status | partial | |
| Confidence | medium | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | The pure selection problem that quickselect solves. |

## The story

We found no source for the exercise itself. Counting items and keeping the most common ones is an everyday programming task.

The interesting part is the selection step. One fast way to find the top k items is quickselect. Tony Hoare published it in 1961 as "Algorithm 65: Find" [S1]. It finds the kth item in O(n) time on average [S1].

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| C. A. R. (Tony) Hoare | Algorithm inventor | 1961 | Developed quickselect, published as "Algorithm 65: Find". | [S1] | high |

## What we could not find

- Who first wrote the top-k-frequent exercise.
- Who first combined counting with a heap for this task.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Quickselect](https://en.wikipedia.org/wiki/Quickselect) | Hoare developed it; "Algorithm 65: Find", CACM 4(7), 1961; O(n) average | Loads. Supports all of them. The article notes it needs more citations. |
