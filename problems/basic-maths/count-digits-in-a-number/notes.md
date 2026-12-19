# Count Digits In A Number

- Link: https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/count-digits-in-a-number
- Step: basic-maths
- Difficulty: E
- Tag: I
- Minutes: 1
- Date: 2026-12-19

## Problem
# Count Digits in a Number

Given an integer `N`, count how many digits are present in it.

Only digits are counted — if the number is negative, the minus sign is **not** a digit.

## Examples

**Example 1**
- Input: `n = 1567`
- Output: `4`
- Explanation: the digits are 1, 5, 6, 7 → count is 4.

**Example 2**
- Input: `n = -980`
- Output: `3`
- Explanation: the minus sign is not counted. The digits are 9, 8, 0.

## Approach — repeated division

Integer-dividing a number by 10 drops its last digit: `1567 -> 156 -> 15 -> 1 -> 0`.
Each step removes exactly one digit, so count the steps until the number becomes 0.

1. Take the absolute value (sign doesn't matter — only digits do).
2. Handle `N = 0` separately → return 1 (zero still has one digit).
3. Loop: `num /= 10` and `count++` until `num == 0`.
4. Return `count`.

**Key points**
- 0 has exactly one digit.
- For negatives, count the digits of the absolute value.

## Complexity
- Time: `O(log10 N)` — one digit removed per iteration.
- Space: `O(1)`.

## Pattern
Count Digits in a Number

## Approach (brute -> better -> optimal)

## Complexity
