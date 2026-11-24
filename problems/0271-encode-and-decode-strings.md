# 271. Encode and Decode Strings

**LeetCode:** [Encode and Decode Strings](https://leetcode.com/problems/encode-and-decode-strings/) (Premium) · **Difficulty:** Medium

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | folklore (exercise); a published format matches the usual answer | [S1] |
| Earliest source | Not found for the exercise. The length-prefix answer matches D. J. Bernstein's netstrings, dated February 1, 1997. | [S1] |
| Year first posed | Not found | none |
| Problem creator | Not found | none |
| First solver | Not found | none |
| Algorithm and inventor | Write each string as its length, a separator, then the string. Netstrings use the form `12:hello world!,`. | [S1], [S2] |
| Years to an efficient solution | Not applicable | |
| Research result? | no | |
| Trace status | partial | |
| Confidence | medium | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [20. Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Both are about reading a string without getting confused by special characters. |

## The story

The usual answer to this problem is to write each string's length before it. That way the decoder never has to guess where a string ends, even if it contains the separator.

That exact idea was written up by D. J. Bernstein in a document called "netstrings", dated February 1, 1997 [S1]. A netstring is a length, a colon, the data, and a comma [S2]. Bernstein's point was that a program can tell in advance whether it has room for the whole string [S1]. Netstrings are used for passing text between programs, and they avoid problems with special end markers such as the null character [S2].

We found no source for the LeetCode exercise itself.

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| D. J. Bernstein | Earlier idea | 1997 | Defined netstrings: length-prefixed strings. | [S1], [S2] | high |

## What we could not find

- Who first wrote the encode/decode exercise.
- Whether length-prefixing was described before 1997.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [D. J. Bernstein, "netstrings" (cr.yp.to)](https://cr.yp.to/proto/netstrings.txt) | Author; date 1997-02-01; length given first so space can be checked in advance | Loads. Supports all of them. |
| S2 | [Wikipedia: Netstring](https://en.wikipedia.org/wiki/Netstring) | Format `length:data,`; example; purpose; avoids terminator problems | Loads. Supports all of them. |

The LeetCode problem is Premium, so we did not open its page.
