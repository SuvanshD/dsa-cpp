# Pattern 20

- Link: https://takeuforward.org/practice/dsa/pattern-20
- Step: pattern
- Difficulty: E
- Tag: I
- Minutes: 3
- Date: 2026-12-18

## Problem
# Pattern 20

**Difficulty:** Easy

## Problem Statement

Given an integer `n`, recreate the pattern shown below for any value of `n`.

The pattern has `2 * n - 1` rows, each `2 * n` characters wide, forming a
symmetric bowtie of stars (the hourglass of Pattern 19 turned inside out):

- **Top half** (rows `i = 1` to `n`): print `i` stars, then `2 * (n - i)`
  spaces, then `i` stars. So the rows widen from the narrowest top row to the
  full-width middle row.
- **Bottom half** (the next `n - 1` rows): mirror the top half, narrowing back
  down.

For example, when `n = 5` the pattern looks like this:

```text
*        *
**      **
***    ***
****  ****
**********
****  ****
***    ***
**      **
*        *
```

Print the pattern in the function given to you.

## Examples

### Example 1

**Input:** `n = 4`

**Output:**

```text
*      *
**    **
***  ***
********
***  ***
**    **
*      *
```

### Example 2

**Input:** `n = 2`

**Output:**

```text
*  *
****
*  *
```

## Constraints

- `1 <= n <= 100`

## Pattern
Pattern 20

## Approach (brute -> better -> optimal)

## Complexity
