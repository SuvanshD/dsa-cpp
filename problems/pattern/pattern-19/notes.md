# Pattern 19

- Link: https://takeuforward.org/practice/dsa/pattern-19
- Step: pattern
- Difficulty: E
- Tag: I
- Minutes: 3
- Date: 2026-12-18

## Problem
# Pattern 19

**Difficulty:** Easy

## Problem Statement

Given an integer `n`, recreate the pattern shown below for any value of `n`.

The pattern has `2 * n` rows, each `2 * n` characters wide, forming a symmetric
hourglass of stars:

- **Top half** (rows `i = 1` to `n`): print `n - i + 1` stars, then `2 * (i - 1)`
  spaces, then `n - i + 1` stars.
- **Bottom half** (the next `n` rows): mirror the top half, from the narrowest
  waist back out to the full-width row.

For example, when `n = 5` the pattern looks like this:

```text
**********
****  ****
***    ***
**      **
*        *
*        *
**      **
***    ***
****  ****
**********
```

Print the pattern in the function given to you.

## Examples

### Example 1

**Input:** `n = 4`

**Output:**

```text
********
***  ***
**    **
*      *
*      *
**    **
***  ***
********
```

### Example 2

**Input:** `n = 2`

**Output:**

```text
****
*  *
*  *
****
```

## Constraints

- `1 <= n <= 100`

## Pattern
Pattern 19

## Approach (brute -> better -> optimal)

## Complexity
