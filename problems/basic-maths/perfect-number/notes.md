# Perfect Number

- Link: https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/perfect-number
- Step: basic-maths
- Difficulty: E
- Tag: I
- Minutes: 5
- Date: 2026-12-20

## Problem
# Perfect Number

## Problem Statement

Given an integer `n`, determine whether it is a perfect number.

A perfect number is a positive integer equal to the sum of its positive divisors excluding itself.

These divisors are called **proper divisors**.

## Examples

### Example 1

```text
Input: n = 6
Output: true
```

**Explanation:** The proper divisors of `6` are `1`, `2`, and `3`.

```text
1 + 2 + 3 = 6
```

Therefore, `6` is a perfect number.

### Example 2

```text
Input: n = 12
Output: false
```

**Explanation:** The proper divisors of `12` are `1`, `2`, `3`, `4`, and `6`.

```text
1 + 2 + 3 + 4 + 6 = 16
```

Since `16 != 12`, `12` is not a perfect number.

## Brute Force Approach: Sum Every Proper Divisor

Every proper divisor of `n` lies between `1` and `n - 1`. We can check every integer in this range and add it to the sum if it divides `n` exactly.

Finally, compare the sum with `n`.

### Algorithm

1. If `n <= 1`, return `false`.
2. Initialize `sum` to `0`.
3. Iterate from `i = 1` to `n - 1`.
4. If `n % i == 0`, add `i` to `sum`.
5. Return `true` if `sum == n`; otherwise, return `false`.

### Key Points

- Numbers less than or equal to `1` are not perfect numbers.
- The number itself must not be added to `sum`.

### Dry Run

For `n = 6`:

| `i` | Divides `6` | `sum` |
| --- | --- | --- |
| 1 | Yes | 1 |
| 2 | Yes | 3 |
| 3 | Yes | 6 |
| 4 | No | 6 |
| 5 | No | 6 |

```text
sum == n
6 == 6
Result: true
```

### Solution

```cpp
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isPerfectNumber(int n) {
        if (n <= 1) {
            return false;
        }

        int sum = 0;

        for (int i = 1; i < n; i++) {
            if (n % i == 0) {
                sum += i;
            }
        }

        return sum == n;
    }
};

int main() {
    int n = 28;
    Solution solution;
    cout << (solution.isPerfectNumber(n) ? "true" : "false") << '\n';
    return 0;
}
```

### Complexity Analysis

- **Time Complexity:** `O(n)` - every number from `1` to `n - 1` may be checked.
- **Space Complexity:** `O(1)` - only a few variables are used.

## Optimal Approach: Sum Divisor Pairs

Divisors usually occur in pairs. If `i` divides `n`, then `n / i` also divides `n`.

For `28`, the pairs are:

```text
1 × 28
2 × 14
4 × 7
```

To find the proper divisor sum, only the smaller divisors need to be searched. This allows the search to stop at `sqrt(n)`.

### Algorithm

1. If `n <= 1`, return `false`.
2. Initialize `sum` to `1`, since `1` is a proper divisor for every `n > 1`.
3. Iterate from `i = 2` while `i <= n / i`.
4. If `n % i == 0`:
   - If `i == n / i`, add `i` once.
   - Otherwise, add both `i` and `n / i`.
5. Return `true` if `sum == n`; otherwise, return `false`.

### Key Points

- `n = 1` is not a perfect number.
- For a perfect square, add the square root only once.
- The original number is never added because only proper divisors are required.

### Dry Run

For `n = 28`:

| `i` | Divides `28` | Pair | Divisors added |
| --- | --- | --- | --- |
| 2 | Yes | `(2, 14)` | `2 + 14 = 16` |
| 4 | Yes | `(4, 7)` | `4 + 7 = 11` |

Initial `sum = 1`.

```text
sum = 1 + 16 + 11 = 28
sum == n
Result: true
```

### Solution

```cpp
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isPerfectNumber(int n) {
        if (n <= 1) {
            return false;
        }

        int sum = 1;

        for (int i = 2; i <= n / i; i++) {
            if (n % i == 0) {
                if (i == n / i) {
                    sum += i;
                } else {
                    sum += i + (n / i);
                }
            }
        }

        return sum == n;
    }
};

int main() {
    int n = 28;
    Solution solution;
    cout << (solution.isPerfectNumber(n) ? "true" : "false") << '\n';
    return 0;
}
```

### Complexity Analysis

- **Time Complexity:** `O(sqrt(n))` - only divisors up to the square root are checked.
- **Space Complexity:** `O(1)` - no extra data structure is used.

## Pattern
Perfect Number

## Approach (brute -> better -> optimal)

## Complexity
