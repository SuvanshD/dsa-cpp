# Pattern 18

- Link: https://takeuforward.org/practice/dsa/pattern-18
- Step: pattern
- Difficulty: E
- Tag: I
- Minutes: 3
- Date: 2026-12-18

## Problem
# Pattern 18

**Difficulty:** Easy

## Problem Statement

Given an integer `n`, recreate the pattern shown below for any value of `n`.

The pattern has `n` rows. Row `i` (1-indexed) prints the consecutive uppercase
letters from the `(n - i + 1)`-th letter up to the `n`-th letter, separated by
spaces. So the first row holds just the `n`-th letter, and each later row adds
the next earlier letter in front, until the last row spans `A` through the
`n`-th letter.

For example, when `n = 5` the pattern looks like this:

```text
E
D E
C D E
B C D E
A B C D E
```

Print the pattern in the function given to you.

## Examples

### Example 1

**Input:** `n = 4`

**Output:**

```text
D
C D
B C D
A B C D
```

### Example 2

**Input:** `n = 2`

**Output:**

```text
B
A B
```

## Constraints

- `1 <= n <= 26`

## Pattern
Pattern 18

## Approach (brute -> better -> optimal)

## Complexity
