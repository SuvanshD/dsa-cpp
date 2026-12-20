# dsa-cpp

My C++ DSA practice log. Each solve is saved with its question link, tagged by
how much help I needed, and committed — so the GitHub streak reflects real work.
Solutions compile with `g++ -std=c++17` and use plain `cin`/`cout` (stdin/stdout
redirection via the VS Code task), not `freopen`.

## Daily flow

Solve in `scratch/demo.cpp` (reads `scratch/input.txt`, writes `scratch/output.txt`
via the **compile and run** task). Optionally paste the full problem statement into
`scratch/problem.md`. When it works, save it:

```
dsa save <question-link>
```

That fills in the problem details (LeetCode links auto-fill title/number/difficulty),
asks for anything missing, writes `problems/<step>/<nnnn-slug>/`, logs it, updates
the table below, resets scratch, and commits + pushes.

**No link?** (e.g. a problem from a lecture) just run `dsa save` with no link — it
titles the entry from `scratch/problem.md`, or asks you (or pass `--title "..."`).
Anything in `scratch/problem.md` is cleaned up and saved into the solution's
`notes.md` under a **## Problem** heading.

**Just watching a lecture / tutorial?** (e.g. learning the C++ STL) paste your
notes into `scratch/note.md`, code along in `scratch/demo.cpp` as usual, and run
`dsa note`. It saves both into `notes/<topic>/<slug>/` — your notes as `notes.md`
and the code you wrote as `code.cpp` (plus `input.txt`/`output.txt` if non-empty)
— then commits + pushes like a solve. But it's logged as a note, so it **never
counts as a solved problem** (it still keeps your streak alive). If `demo.cpp` is
still the bare template, no `code.cpp` is saved.

### Commands

| Command | What it does |
| ------- | ------------ |
| `dsa save <link>` | save the current scratch solution (`--file x.cpp` for phone code, `--keep` to keep scratch, `--no-push` to stay local) |
| `dsa note [link]` | save lecture notes (`scratch/note.md`) + the code you wrote (`scratch/demo.cpp`) to `notes/<topic>/<slug>/` (`--title`, `--topic`, `--time`, `--keep`) — not counted as a solve |
| `dsa push` | push commits queued while offline |
| `dsa revise "<slug>" --tag I --time N` | log a re-solve and advance its revision date |
| `dsa due` | problems due for spaced revision (+3 / +10 / +30 days) |
| `dsa status` | streak, this week's solves by tag (target: 28 independent), totals |

Tags: **I** independent · **H** needed a hint · **S** looked at a solution.
Difficulty: **E** / **M** / **H**.

### VS Code

Run **Terminal → Run Task… → save solution** to save without leaving the editor
(it prompts for link, step, tag, difficulty, minutes, pattern), or **push queued**
to push. To bind a key, add to your `keybindings.json`:

```json
{ "key": "ctrl+alt+s", "command": "workbench.action.tasks.runTask", "args": "save solution" }
```

## Progress

<!-- STATS:START -->
**Total solved:** 33  |  **Independent:** 32  **Hint:** 1  **Solution:** 0  |  **Notes:** 1  |  **Current streak:** 3 day(s)

### basic-maths
| # | Problem | Difficulty | Tag | Date | Solution |
| - | ------- | ---------- | --- | ---- | -------- |
| 1 | [Count Digits In A Number](https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/count-digits-in-a-number) | E | I | 2026-12-19 | [cpp](problems/basic-maths/count-digits-in-a-number/solution.cpp) |
| 2 | [Count Odd Digits In A Number](https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/count-odd-digits-in-a-number) | E | I | 2026-12-20 | [cpp](problems/basic-maths/count-odd-digits-in-a-number/solution.cpp) |
| 3 | [Reverse Digits Of A Number](https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/reverse-digits-of-a-number) | E | I | 2026-12-20 | [cpp](problems/basic-maths/reverse-digits-of-a-number/solution.cpp) |
| 4 | [Check Whether A Number Is A Palindrome](https://takeuforward.org/blogs/data-structure-and-algorithm/strings/check-whether-a-number-is-a-palindrome) | E | I | 2026-12-20 | [cpp](problems/basic-maths/check-whether-a-number-is-a-palindrome/solution.cpp) |
| 5 | [Find The Largest Digit In A Number](https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/find-the-largest-digit-in-a-number) | E | I | 2026-12-20 | [cpp](problems/basic-maths/find-the-largest-digit-in-a-number/solution.cpp) |
| 6 | [Armstrong Number](https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/armstrong-number) | E | I | 2026-12-20 | [cpp](problems/basic-maths/armstrong-number/solution.cpp) |
| 7 | [Count Divisors](https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/count-divisors) | E | I | 2026-12-20 | [cpp](problems/basic-maths/count-divisors/solution.cpp) |
| 8 | [Check Whether A Number Is Prime](https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/check-whether-a-number-is-prime) | E | I | 2026-12-20 | [cpp](problems/basic-maths/check-whether-a-number-is-prime/solution.cpp) |
| 9 | [Factorial Of A Number](https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/factorial-of-a-number) | E | I | 2026-12-20 | [cpp](problems/basic-maths/factorial-of-a-number/solution.cpp) |
| 10 | [Perfect Number](https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/perfect-number) | E | I | 2026-12-20 | [cpp](problems/basic-maths/perfect-number/solution.cpp) |
| 11 | [Gcd Euclidean Algorithm](https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/gcd-euclidean-algorithm) | E | H | 2026-12-20 | [cpp](problems/basic-maths/gcd-euclidean-algorithm/solution.cpp) |

### pattern
| # | Problem | Difficulty | Tag | Date | Solution |
| - | ------- | ---------- | --- | ---- | -------- |
| 1 | [Pattern 1](https://takeuforward.org/practice/dsa/pattern-1) | E | I | 2026-12-15 | [cpp](problems/pattern/pattern-1/solution.cpp) |
| 2 | [Pattern 2](https://takeuforward.org/practice/dsa/pattern-2) | E | I | 2026-12-15 | [cpp](problems/pattern/pattern-2/solution.cpp) |
| 3 | [Pattern 3](https://takeuforward.org/practice/dsa/pattern-3) | E | I | 2026-12-15 | [cpp](problems/pattern/pattern-3/solution.cpp) |
| 4 | [Pattern 4](https://takeuforward.org/practice/dsa/pattern-4) | E | I | 2026-12-15 | [cpp](problems/pattern/pattern-4/solution.cpp) |
| 5 | [Pattern 5](https://takeuforward.org/practice/dsa/pattern-5) | E | I | 2026-12-15 | [cpp](problems/pattern/pattern-5/solution.cpp) |
| 6 | [Pattern 6](https://takeuforward.org/practice/dsa/pattern-6) | E | I | 2026-12-15 | [cpp](problems/pattern/pattern-6/solution.cpp) |
| 7 | [Pattern 7](https://takeuforward.org/practice/dsa/pattern-7) | E | I | 2026-12-15 | [cpp](problems/pattern/pattern-7/solution.cpp) |
| 8 | [Pattern 8](https://takeuforward.org/practice/dsa/pattern-8) | E | I | 2026-12-15 | [cpp](problems/pattern/pattern-8/solution.cpp) |
| 9 | [Pattern 9](https://takeuforward.org/practice/dsa/pattern-9) | E | I | 2026-12-15 | [cpp](problems/pattern/pattern-9/solution.cpp) |
| 10 | [Pattern 10](https://takeuforward.org/practice/dsa/pattern-10) | E | I | 2026-12-15 | [cpp](problems/pattern/pattern-10/solution.cpp) |
| 11 | [Pattern 11](https://takeuforward.org/practice/dsa/pattern-11?sidebar=0) | E | I | 2026-12-15 | [cpp](problems/pattern/pattern-11/solution.cpp) |
| 12 | [Pattern 12](https://takeuforward.org/practice/dsa/pattern-12) | E | I | 2026-12-15 | [cpp](problems/pattern/pattern-12/solution.cpp) |
| 13 | [Pattern 13](https://takeuforward.org/practice/dsa/pattern-13) | E | I | 2026-12-15 | [cpp](problems/pattern/pattern-13/solution.cpp) |
| 14 | [Pattern 14](https://takeuforward.org/practice/dsa/pattern-14) | E | I | 2026-12-15 | [cpp](problems/pattern/pattern-14/solution.cpp) |
| 15 | [Pattern 15](https://takeuforward.org/practice/dsa/pattern-15) | E | I | 2026-12-16 | [cpp](problems/pattern/pattern-15/solution.cpp) |
| 16 | [Pattern 16](https://takeuforward.org/practice/dsa/pattern-16) | E | I | 2026-12-18 | [cpp](problems/pattern/pattern-16/solution.cpp) |
| 17 | [Pattern 17](https://takeuforward.org/practice/dsa/pattern-17) | E | I | 2026-12-18 | [cpp](problems/pattern/pattern-17/solution.cpp) |
| 18 | [Pattern 18](https://takeuforward.org/practice/dsa/pattern-18) | E | I | 2026-12-18 | [cpp](problems/pattern/pattern-18/solution.cpp) |
| 19 | [Pattern 19](https://takeuforward.org/practice/dsa/pattern-19) | E | I | 2026-12-18 | [cpp](problems/pattern/pattern-19/solution.cpp) |
| 20 | [Pattern 20](https://takeuforward.org/practice/dsa/pattern-20) | E | I | 2026-12-18 | [cpp](problems/pattern/pattern-20/solution.cpp) |
| 21 | [Pattern 21](https://takeuforward.org/practice/dsa/pattern-21) | E | I | 2026-12-18 | [cpp](problems/pattern/pattern-21/solution.cpp) |
| 22 | [Pattern 22](https://takeuforward.org/practice/dsa/pattern-22) | E | I | 2026-12-18 | [cpp](problems/pattern/pattern-22/solution.cpp) |

### Tutorial notes
| Topic | Note | Date | Link |
| ----- | ---- | ---- | ---- |
| c-stl | [C++ STL for Beginners](notes/c-stl/c-stl-for-beginners/notes.md) | 2026-12-19 | [source](https://takeuforward.org/blogs/data-structure-and-algorithm/programming-fundamentals/c-stl-for-beginners?source=strivers-a2z-dsa-sheet) |

<!-- STATS:END -->
