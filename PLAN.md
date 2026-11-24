# Plan

We will start small: three problems, done well, with sources. Then we will grow to about 25 and share the repo.

## Goal

Show where well-known LeetCode problems came from, and who was behind them. Back every claim with a source. Say "not found" when the record is missing.

## Version 1: what we build first

1. Set up the repo: README, this plan, the contributing rules, a page template and a CSV file. (Done.)
2. Research three pilot problems (first pass done 2026-11-24). The histogram problem stays as the anchor. The two Medium problems are already solved in [neetcode-submissions](https://github.com/mutaiib/neetcode-submissions):
   - 84 Largest Rectangle in Histogram (Hard)
   - 15 3Sum (Medium)
   - 739 Daily Temperatures (Medium)
3. Write one page per problem using the template, and fill in its row in the table and the CSV.
4. Review the pilot. Which fields were hard to fill? Which were useless? Change the template to match.

Version 1 is done when all three pages are written and every claim links to a source.

## Version 2: grow and share

1. Add problems as they get solved in neetcode-submissions, mixing Medium and Hard. Good next picks: 42 Trapping Rain Water, then classics such as 53 Maximum Subarray, 1143 Longest Common Subsequence, 743 Network Delay Time (Dijkstra) and 416 Partition Equal Subset Sum (knapsack). Aim for about 25.
2. Research them five at a time.
3. Add a short summary to the README. For example: how many problems came from papers, contests or books, and how many we could not trace.
4. Make the repo public and share it.

## Later ideas (not now)

- A page for each person, listing every problem they are linked to.
- A small script that builds the README table from the CSV.
- A website on top of the data.

## Open questions

- Is 743 the best stand-in for Dijkstra, and 416 for knapsack? Neither problem uses the classic name.
- How far should "Compares to" reach? For now: only problems that use the same core idea.
- Should we include famous problems that are not on LeetCode?
- Do we accept outside contributions in version 1, or wait until version 2?
