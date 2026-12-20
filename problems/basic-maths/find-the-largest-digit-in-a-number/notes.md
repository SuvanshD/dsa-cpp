# Find The Largest Digit In A Number

- Link: https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/find-the-largest-digit-in-a-number
- Step: basic-maths
- Difficulty: E
- Tag: I
- Minutes: 2
- Date: 2026-12-20

## Problem
# Find the Largest Digit in a Number

## Problem Statement

Given an integer `n`, find the largest digit present in it.

## Examples

### Example 1

```text
Input: n = 58241
Output: 8
```

**Explanation:** The digits are `5`, `8`, `2`, `4`, and `1`. The largest digit is `8`.

### Example 2

```text
Input: n = 70039
Output: 9
```

**Explanation:** The digits are `7`, `0`, `0`, `3`, and `9`. The largest digit is `9`.

## Digit Traversal Approach

To find the largest digit, inspect every digit exactly once.

The expression `n % 10` extracts the last digit. For example:

```text
58241 % 10 = 1
```

Compare the extracted digit with the largest digit found so far. Then remove the last digit using integer division:

```text
n /= 10
```

Repeating this process until `n` becomes `0` leaves the maximum digit in `largest`.

## Algorithm

1. Convert `n` to a positive value because the minus sign does not affect the digits.
2. If `n` is `0`, return `0`.
3. Initialize `largest` to `0`.
4. Repeatedly extract the last digit using `n % 10`.
5. If the extracted digit is greater than `largest`, update `largest`.
6. Remove the extracted digit using `n /= 10`.
7. Continue until `n` becomes `0`.
8. Return `largest`.

## Key Points

- If `largest` becomes `9`, no further digit can be larger.
- If `n` is `0`, the largest digit is `0`.
- For negative inputs, ignore the sign by taking the absolute value.

## Dry Run

For `n = 58241`:

| `n` | Extracted digit | `largest` |
| --- | --- | --- |
| 58241 | 1 | 1 |
| 5824 | 4 | 4 |
| 582 | 2 | 4 |
| 58 | 8 | 8 |
| 5 | 5 | 8 |
| 0 | - | 8 |

The largest digit is `8`.

## Solution

```cpp
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int findLargestDigit(long long n) {
        n = llabs(n);

        if (n == 0) {
            return 0;
        }

        int largest = 0;

        while (n > 0) {
            int digit = n % 10;

            if (digit > largest) {
                largest = digit;
            }

            n /= 10;
        }

        return largest;
    }
};

int main() {
    Solution solution;
    long long n = 58241;
    cout << solution.findLargestDigit(n) << "\n";
    return 0;
}
```

## Complexity Analysis

- **Time Complexity:** `O(log10 N)` - one iteration is required for each digit.
- **Space Complexity:** `O(1)` - only a constant amount of extra space is used.

## Pattern
Largest Digit in a Number

## Approach (brute -> better -> optimal)

## Complexity
