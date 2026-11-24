# How to add or edit a problem

Copy [`problems/_template.md`](problems/_template.md), name it with the LeetCode number and title (for example `0084-largest-rectangle-in-histogram.md`), and fill it in. Then add a row for it in `data/problems.csv` and run `python3 scripts/build_readme.py` to rebuild the README table.

## The fields

| Field | What to write |
|-------|---------------|
| LeetCode number and title | As shown on LeetCode, with a link. |
| Difficulty | Easy, Medium or Hard, as LeetCode labels it. |
| Compares to | Other LeetCode problems that use the same core idea, with one line on what they share. For example, two problems that both use a stack of unfinished items. |
| Origin type | One of: `paper`, `book`, `contest`, `folklore`, `unknown`. Use `folklore` when the problem is widely known but has no clear first source. |
| Earliest source | The oldest document we found that states the problem. Give its title, year and a link. |
| Year first posed | The year of the earliest source. |
| Problem creator | The person who first stated the problem, or "Not found". |
| First solver | The person who first published a working solution, or "Not found". |
| Algorithm and inventor | The algorithm behind the best known solution, and who published it first. |
| Years to an efficient solution | Years between the first statement of the problem and the first published fast solution, if both are known. |
| Research result? | `yes` if the best solution first appeared in a paper or thesis, `no` if not, `unknown` if we can't tell. |
| Trace status | `found`, `partial` or `missing` (see below). |
| Confidence | `high`, `medium` or `low` (see below). |
| Sources | Every link you used, with the date you checked it. |

## People and their roles

One person can have more than one role, and one problem can have many people. Keep the roles apart:

- **Problem creator:** first stated the problem.
- **First solver:** first published a working solution.
- **Algorithm inventor:** created the method the best solution uses.
- **Earlier idea:** did older math or research that the problem builds on.
- **Archiver:** added the problem to a judge site or archive, such as SPOJ or UVa. An archiver is not the creator. For example, the [SPOJ page for HISTOGRA](https://www.spoj.com/problems/HISTOGRA/) credits one person with adding the problem and names the University of Ulm Local Contest 2003 as its source. It does not name who wrote the problem.
- **Popularizer:** made the problem widely known, for example in a well-known book or course, or gave it the name people use.
- **Research contributor:** published a later result that changed what we know, such as a faster algorithm or a lower bound.

## Which sources count

Use the best source you can find, in this order:

1. **The original document:** the paper, the book, or the contest problem set.
2. **A later academic source** that cites the original, such as a survey paper or textbook.
3. **A judge site page** (SPOJ, UVa, Codeforces) that names a contest as the source.
4. **Blogs, forums and Wikipedia:** use these only to find leads. Never use them as the only source for a claim.

## Trace status

- **Found:** we have the original source, or a reliable copy of it.
- **Partial:** we know where the problem came from, but we can't open the original or can't name the people.
- **Missing:** we found no source older than the coding sites.

## Confidence

- **High:** the original source says it directly.
- **Medium:** a reliable later source says it, but we haven't seen the original.
- **Low:** only one weak source, or we are reading between the lines.

## Checking sources

Every page ends with a Sources table. Give each source an ID (S1, S2, ...) and cite it next to each claim.

For each source:

1. Open the link yourself. Do not cite a link you have not opened.
2. Check that the page says what you claim. A search result snippet is not enough.
3. Record the result: does it load, does it support the claim, and the date you checked.
4. If a link breaks or does not support the claim, fix the claim, find a better source, or remove the claim.

## Ground rules

- Write "Not found" instead of guessing.
- Link to LeetCode. Do not copy problem statements. LeetCode links are for navigation, not sources.
- Every claim needs a source link.
