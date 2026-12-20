# Count Odd Digits In A Number

- Link: https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/count-odd-digits-in-a-number
- Step: basic-maths
- Difficulty: E
- Tag: I
- Minutes: 1
- Date: 2026-12-20

## Problem
# Count Odd Digits in a Number

## Problem Statement

Given an integer `n`, return the number of odd digits in its decimal representation.

A digit is odd if it is not divisible by 2.

### Examples

**Example 1**

```text
Input:  n = 45231
Output: 3
```

**Explanation:** The odd digits are `5`, `3`, and `1`.

**Example 2**

```text
Input:  n = 2048
Output: 0
```

**Explanation:** Every digit in `2048` is even.

**Example 3**

```text
Input:  n = -135
Output: 3
```

**Explanation:** The minus sign is not a digit, so the digits `1`, `3`, and `5` are counted.

### Constraints

- `n` is an integer within the supported range of the platform.
- The function should return `0` for `n = 0`.
- If negative values are allowed, the sign should be ignored.

## Approach: Repeatedly Extract the Last Digit

The easiest digit to access is the last digit. It can be extracted with:

```cpp
digit = num % 10;
```

After checking the digit, remove it with:

```cpp
num /= 10;
```

For example, start with `45231`:

```text
45231 -> digit 1 -> 4523
4523  -> digit 3 -> 452
452   -> digit 2 -> 45
45    -> digit 5 -> 4
4     -> digit 4 -> 0
```

Only `1`, `3`, and `5` are odd, so the answer is `3`.

## Algorithm

1. Convert `n` to a non-negative value using a wider integer type.
2. Initialize `count` to `0`.
3. Repeat while `num` is greater than `0`:
   - Extract the last digit as `digit = num % 10`.
   - If `digit % 2 != 0`, increment `count`.
   - Remove the last digit using `num /= 10`.
4. Return `count`.

For `n = 0`, the loop does not execute and the returned count is `0`.

## C++ Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int countOddDigits(int n) {
        long long num = llabs(static_cast<long long>(n));
        int count = 0;

        while (num > 0) {
            int digit = static_cast<int>(num % 10);

            if (digit % 2 != 0) {
                count++;
            }

            num /= 10;
        }

        return count;
    }
};

int main() {
    int n = 45231;

    Solution solution;
    cout << solution.countOddDigits(n) << '\n';

    return 0;
}
```

Using `long long` for the working value makes the conversion safe for negative 32-bit integers, including `INT_MIN`.

## Complexity Analysis

- **Time Complexity:** `O(log10 |n|)` - one iteration processes each decimal digit.
- **Space Complexity:** `O(1)` - no extra data structure is used.

## Pattern
Count Odd Digits

## Approach (brute -> better -> optimal)

## Complexity
