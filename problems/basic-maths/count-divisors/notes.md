# Count Divisors

- Link: https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/count-divisors
- Step: basic-maths
- Difficulty: E
- Tag: I
- Minutes: 6
- Date: 2026-12-20

## Problem
# Count Divisors

## Problem Statement

Given a positive integer `n`, return the total number of its positive divisors.

A divisor is a positive integer that divides `n` completely, leaving a remainder of `0`.

## Examples

### Example 1

```text
Input: n = 12
Output: 6
```

**Explanation:** The positive divisors of `12` are `1`, `2`, `3`, `4`, `6`, and `12`.

### Example 2

```text
Input: n = 25
Output: 3
```

**Explanation:** The positive divisors of `25` are `1`, `5`, and `25`.

## Brute Force Approach: Check Every Number

Every positive divisor of `n` lies between `1` and `n`. Therefore, we can check every integer in this range and count those that divide `n` exactly.

### Algorithm

1. Initialize `count` to `0`.
2. Iterate from `i = 1` to `i = n`.
3. If `n % i == 0`, increment `count`.
4. Return `count`.

### Dry Run

For `n = 12`:

```text
i = 1  12 % 1  = 0  count = 1
i = 2  12 % 2  = 0  count = 2
i = 3  12 % 3  = 0  count = 3
i = 4  12 % 4  = 0  count = 4
i = 6  12 % 6  = 0  count = 5
i = 12 12 % 12 = 0  count = 6
```

The remaining values do not divide `12` exactly.

### Solution

```cpp
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int countDivisors(int n) {
        int count = 0;

        for (int i = 1; i <= n; i++) {
            if (n % i == 0) {
                count++;
            }
        }

        return count;
    }
};

int main() {
    int n = 12;
    Solution solution;
    cout << solution.countDivisors(n) << '\n';
    return 0;
}
```

### Complexity Analysis

- **Time Complexity:** `O(n)` - every integer from `1` to `n` is checked.
- **Space Complexity:** `O(1)` - only a constant amount of extra space is used.

## Optimal Approach: Check Divisor Pairs

Divisors occur in pairs. For example, if `i` divides `12`, then `12 / i` is also a divisor:

```text
1  × 12
2  × 6
3  × 4
```

Therefore, it is enough to check values only up to `sqrt(n)`. Once a divisor `i` is found, its paired divisor `n / i` is already known.

### Algorithm

1. Initialize `count` to `0`.
2. Iterate from `i = 1` while `i * i <= n`.
3. If `n % i != 0`, continue.
4. If `i * i == n`, add only `1` to `count` because the pair has the same value.
5. Otherwise, add `2` to `count` for the two distinct divisors `i` and `n / i`.
6. Return `count`.

### Dry Run

For `n = 12`:

| `i` | `i` divides `12` | `n / i` | Divisors added |
| --- | --- | --- | --- |
| 1 | Yes | 12 | 2 |
| 2 | Yes | 6 | 2 |
| 3 | Yes | 4 | 2 |
| 4 | No | - | 0 |

The final count is `2 + 2 + 2 = 6`.

For `n = 25`, `i = 1` adds `2` divisors for the pair `(1, 25)`, and `i = 5` adds `1` divisor because it is the square root. The final count is `2 + 1 = 3`.

### Solution

```cpp
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int countDivisors(int n) {
        int count = 0;

        for (int i = 1; i * i <= n; i++) {
            if (n % i == 0) {
                if (i * i == n) {
                    count += 1;
                } else {
                    count += 2;
                }
            }
        }

        return count;
    }
};

int main() {
    int n = 12;
    Solution solution;
    cout << solution.countDivisors(n) << '\n';
    return 0;
}
```

### Key Points

- For a perfect square, count the square root only once.
- For a non-perfect square, count both divisors in every valid pair.

### Complexity Analysis

- **Time Complexity:** `O(sqrt(n))` - only numbers up to the square root are checked.
- **Space Complexity:** `O(1)` - no extra data structure is used.

## Pattern
Count Divisors

## Approach (brute -> better -> optimal)

## Complexity
