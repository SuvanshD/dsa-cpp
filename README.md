# dsa-cpp

My C++ DSA practice log. Each solve is saved with its question link, tagged by
how much help I needed, and committed — so the GitHub streak reflects real work.
Solutions compile with `g++ -std=c++17` and use plain `cin`/`cout` (stdin/stdout
redirection via the VS Code task), not `freopen`.

## Daily flow

Solve in `scratch/demo.cpp` (reads `scratch/input.txt`, writes `scratch/output.txt`
via the **compile and run** task). When it works, save it:

```
dsa save <question-link>
```

That fills in the problem details (LeetCode links auto-fill title/number/difficulty),
asks for anything missing, writes `problems/<step>/<nnnn-slug>/`, logs it, updates
the table below, resets scratch, and commits + pushes.

### Commands

| Command | What it does |
| ------- | ------------ |
| `dsa save <link>` | save the current scratch solution (`--file x.cpp` for phone code, `--keep` to keep scratch, `--no-push` to stay local) |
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
**Total solved:** 2  |  **Independent:** 0  **Hint:** 0  **Solution:** 2  |  **Current streak:** 1 day(s)

### arrays
| # | Problem | Difficulty | Tag | Date | Solution |
| - | ------- | ---------- | --- | ---- | -------- |
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | E | S | 2026-12-14 | [cpp](problems/arrays/two-sum/solution.cpp) |
| 2 | [Two Sum](https://leetcode.com/problems/two-sum/) | E | S | 2026-12-14 | [cpp](problems/arrays/two-sum/solution.cpp) |

<!-- STATS:END -->
