# 141. Linked List Cycle

**LeetCode:** [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) · **Difficulty:** Easy

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | book | [S1] |
| Earliest source | Donald Knuth, *The Art of Computer Programming*, Vol. 2, 1969, page 7, exercises 6 and 7 | [S1] |
| Year first posed | 1969 in print | [S1] |
| Problem creator | Not found | none |
| First solver | Robert W. Floyd, by Knuth's credit. Floyd never published it. | [S1] |
| Algorithm and inventor | Floyd's "tortoise and hare": one pointer moves one step, the other two steps; if they meet, there is a loop | [S1] |
| Years to an efficient solution | Not known | |
| Research result? | Partly. Credited by Knuth, but not in any paper by Floyd. | [S1] |
| Trace status | partial | |
| Confidence | medium | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [142. Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | Same two pointers, then find where the loop starts. |
| [287. Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) | Treat the array as a linked list and run the same method. |

## The story

The two-pointer method is named after Robert Floyd, but it does not appear in anything Floyd published [S1]. The first known appearance in print is Donald Knuth's 1969 book, which credits Floyd without a citation [S1]. So the credit may be what researchers call a "folk theorem": widely repeated, never formally written down.

The same idea has real uses. John Pollard's 1975 method for factoring large numbers depends on detecting a cycle [S1]. In 1980, Richard Brent published a different two-pointer method. He claimed it was about 36% faster on average [S1].

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Robert W. Floyd | Algorithm inventor | Before 1969 | Credited by Knuth; not in Floyd's published work. | [S1] | medium |
| Donald Knuth | Popularizer | 1969 | First known appearance in print, as exercises in Vol. 2. | [S1] | high |
| John Pollard | Research contributor | 1975 | Used cycle detection to factor numbers. | [S1] | high |
| Richard P. Brent | Research contributor | 1980 | A faster alternative method. | [S1] | high |

## What we could not find

- Any paper or note by Floyd describing the method.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Cycle detection](https://en.wikipedia.org/wiki/Cycle_detection) | Not in Floyd's published work; Knuth 1969, Vol. II p. 7 ex. 6–7, credits Floyd; folk theorem; Pollard 1975; Brent 1980 and 36% | Loads. Supports all of them. |

Not yet checked: Knuth's book itself.
