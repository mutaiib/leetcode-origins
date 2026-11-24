# 242. Valid Anagram

**LeetCode:** [Valid Anagram](https://leetcode.com/problems/valid-anagram/) · **Difficulty:** Easy

## Summary

| Field | Value | Source |
|-------|-------|--------|
| Origin type | folklore (word play) | [S1] |
| Earliest source | Anagrams are traced to the Greek poet Lycophron, 3rd century BC, though this rests on a 12th-century account. | [S1] |
| Year first posed | 3rd century BC (anagrams); not found (the exercise) | [S1] |
| Problem creator | Not found | none |
| First solver | Not found | none |
| Algorithm and inventor | Count each letter, or sort both words and compare. No inventor found. | none |
| Years to an efficient solution | Not applicable | |
| Research result? | no | |
| Trace status | missing (exercise); the word game is ancient | |
| Confidence | medium | |

## Compares to

| Problem | What they share |
|---------|-----------------|
| [49. Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Same check, used as a key to group many words. |

## The story

The coding exercise has no known source. The word game is very old. Anagrams are traced back at least to the Greek poet Lycophron in the 3rd century BC [S1]. That claim relies on an account written by John Tzetzes in the 12th century, so it is uncertain [S1].

Scientists used anagrams to claim discoveries without revealing them. Galileo hid his 1610 discovery about Saturn in an anagram [S1]. Robert Hooke first published Hooke's law as the anagram "ceiiinosssttuv" [S1]. To check a claim like that, you do exactly what this problem asks: compare the letter counts.

## People

| Person | Role | Year | What the source says | Source | Confidence |
|--------|------|------|----------------------|--------|------------|
| Lycophron | Earlier idea | 3rd century BC | Earliest named anagram maker, per a 12th-century account. | [S1] | low |
| Galileo Galilei | Earlier idea | 1610 | Used an anagram to claim a discovery about Saturn. | [S1] | high |
| Robert Hooke | Earlier idea | 1660 | Published Hooke's law as an anagram. | [S1] | high |

## What we could not find

- Who first wrote the anagram check as a programming exercise.

## Sources

Each link was opened on 2026-11-24 and checked against the claim it supports.

| ID | Source | Supports | Result |
|----|--------|----------|--------|
| S1 | [Wikipedia: Anagram](https://en.wikipedia.org/wiki/Anagram) | Lycophron and the Tzetzes caveat; Galileo 1610; Hooke 1660 and "ceiiinosssttuv" | Loads. Supports all of them. |
