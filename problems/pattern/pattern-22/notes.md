# Pattern 22

- Link: https://takeuforward.org/practice/dsa/pattern-22
- Step: pattern
- Difficulty: E
- Tag: I
- Minutes: 5
- Date: 2026-12-18

## Problem
# Pattern 22

**Difficulty:** Easy

## Problem Statement

Given an integer `n`, recreate the pattern shown below for any value of `n`.

The pattern is a `(2*n - 1) x (2*n - 1)` grid of concentric square "rings" of
numbers. Each cell holds `n - d`, where `d` is the cell's distance to the
nearest edge of the grid (the minimum of its distances to the top, bottom,
left, and right borders). So the outermost ring is all `n`, the next ring in is
`n - 1`, and so on down to a single `1` at the center. Values in a row are
separated by spaces.

For example, when `n = 5` the pattern looks like this:

```text
5 5 5 5 5 5 5 5 5
5 4 4 4 4 4 4 4 5
5 4 3 3 3 3 3 4 5
5 4 3 2 2 2 3 4 5
5 4 3 2 1 2 3 4 5
5 4 3 2 2 2 3 4 5
5 4 3 3 3 3 3 4 5
5 4 4 4 4 4 4 4 5
5 5 5 5 5 5 5 5 5
```

Print the pattern in the function given to you.

## Examples

### Example 1

**Input:** `n = 4`

**Output:**

```text
4 4 4 4 4 4 4
4 3 3 3 3 3 4
4 3 2 2 2 3 4
4 3 2 1 2 3 4
4 3 2 2 2 3 4
4 3 3 3 3 3 4
4 4 4 4 4 4 4
```

### Example 2

**Input:** `n = 2`

**Output:**

```text
2 2 2
2 1 2
2 2 2
```

## Constraints

- `1 <= n <= 100`

## Pattern
Pattern 22

## Approach (brute -> better -> optimal)

## Complexity
