# Diode-free keyboard matrices with 6-key rollover

Ten wiring matrices with more keys than the table in Peter Cock's post
[Small girth 8 graphs for keyboard wiring](https://astrobeano.blogspot.com/2026/01/small-girth-8-graphs-for-keyboard-wiring.html).

| Pins | Keys in the post | Keys here |
|---:|---:|---:|
| 19 | 23 | 24 |
| 21 | 26 | 27 |
| 22 | 28 | 29 |
| 36 | 54 | 55 |
| 38 | 57 | 58 |
| 40 | 60 | 63 |
| 44 | 66 | 70 |
| 48 | 72 | 80 |
| 52 | 78 | 87 |
| 55 | 90 | 94 |

Each CSV file is one matrix. Rows (R) and columns (C) are pins, a number is a key, and an empty cell means no key.

The key counts are not new. They match the maximum values for bipartite graphs of girth at least 8 listed by
[Narjess Afzaly and Brendan McKay](https://users.cecs.anu.edu.au/~bdm/data/extremal.html).
Run `python3 check.py` to check the files.

The matrices have only been checked on a computer. Nobody has built or measured them.
They were found with the help of AI (Codex) and checked with a separate program written by Claude.
