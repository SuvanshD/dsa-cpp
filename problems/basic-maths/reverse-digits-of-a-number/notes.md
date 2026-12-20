# Reverse Digits Of A Number

- Link: https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/reverse-digits-of-a-number
- Step: basic-maths
- Difficulty: E
- Tag: I
- Minutes: 5
- Date: 2026-12-20

## Problem
# Reverse Digits of a Number

## Problem Statement

Given an integer `n`, return the number formed by reversing its decimal digits.

The sign is preserved, and trailing zeroes are removed naturally because the reversed result does not keep leading zeroes.

### Examples

**Example 1**

```text
Input:  n = 12345
Output: 54321
```

**Explanation:** Reading the digits from right to left gives `54321`.

**Example 2**

```text
Input:  n = -1200
Output: -21
```

**Explanation:** Reversing `1200` gives `21`. Restoring the negative sign gives `-21`.

**Example 3**

```text
Input:  n = 0
Output: 0
```

**Explanation:** The reversed representation of zero is zero.

### Constraints

- `n` is an integer within the supported range of the platform.
- The sign should be preserved for negative values.
- Trailing zeroes in `n` disappear as leading zeroes in the reversed value.
- The reversed result must fit within the return type.

## Approach: Repeatedly Extract and Append Digits

The last digit of `n` can be extracted using modulo:

```cpp
digit = num % 10;
```

To place this digit at the end of the reversed number, shift the existing result left and append the digit:

```cpp
reversed = reversed * 10 + digit;
```

Finally, remove the processed digit:

```cpp
num /= 10;
```

Reversing `1203`, for example:

```text
num = 1203, reversed = 0
digit = 3, reversed = 3,   num = 120
digit = 0, reversed = 30,  num = 12
digit = 2, reversed = 302, num = 1
digit = 1, reversed = 3021, num = 0
```

The result is `3021`.

## Algorithm

1. Remember whether `n` is negative.
2. Convert `n` to a non-negative `long long` value using a widened type.
3. Initialize `reversed` to `0`.
4. Repeat while `num` is greater than `0`:
   - Extract the last digit using `num % 10`.
   - Append it with `reversed = reversed * 10 + digit`.
   - Remove the last digit using `num /= 10`.
5. Restore the negative sign if `n` was negative.
6. Return `reversed`.

For `n = 0`, the loop does not execute and `reversed` remains `0`.

## Dry Run: `n = -1200`

| Step | `num` | Extracted digit | `reversed` |
| --- | --- | --- | --- |
| Initial | 1200 | - | 0 |
| 1 | 120 | 0 | 0 |
| 2 | 12 | 0 | 0 |
| 3 | 1 | 2 | 2 |
| 4 | 0 | 1 | 21 |

Restore the negative sign: `-21`.

## C++ Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    long long reverseNumber(int n) {
        bool isNegative = n < 0;
        long long num = llabs(static_cast<long long>(n));
        long long reversed = 0;

        while (num > 0) {
            int digit = static_cast<int>(num % 10);
            reversed = reversed * 10 + digit;
            num /= 10;
        }

        return isNegative ? -reversed : reversed;
    }
};

int main() {
    int n = -1200;

    Solution solution;
    cout << solution.reverseNumber(n) << '\n';

    return 0;
}
```

Converting `n` to `long long` before taking its absolute value avoids overflow for `INT_MIN`.

## Complexity Analysis

- **Time Complexity:** `O(log10 |n|)` - one iteration is required for each decimal digit.
- **Space Complexity:** `O(1)` - only a few integer variables are used.

## Pattern
Reverse Digits of a Number

## Approach (brute -> better -> optimal)

## Complexity
