# Check Whether A Number Is Prime

- Link: https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/check-whether-a-number-is-prime
- Step: basic-maths
- Difficulty: E
- Tag: I
- Minutes: 5
- Date: 2026-12-20

## Problem
# Check Whether a Number Is Prime

## Problem Statement

Given an integer `n`, determine whether it is a prime number.

Return `true` if `n` is prime and `false` otherwise.

A prime number is a positive integer greater than `1` that has no positive divisors other than `1` and itself.

## Examples

### Example 1

```text
Input: n = 7
Output: true
```

**Explanation:** `7` is divisible only by `1` and `7`, so it is prime.

### Example 2

```text
Input: n = 12
Output: false
```

**Explanation:** `12` is divisible by `2`, `3`, `4`, and `6`, as well as `1` and `12`, so it is not prime.

## Brute Force Approach: Check Every Divisor

If a number `n` has a divisor in the range `2` to `n - 1`, it is not prime.

## Algorithm

1. If `n <= 1`, return `false`.
2. Iterate from `i = 2` to `i = n - 1`.
3. If `n % i == 0`, return `false`.
4. If no divisor is found, return `true`.

### Key Points

- `1` is not prime because it has only one positive divisor.
- `0` and negative numbers are not prime.

### Dry Run

For `n = 12`:

| `i` | `n % i` | Result |
| --- | --- | --- |
| 2 | 0 | Not prime |

The loop stops immediately because a divisor has been found.

### Solution

```cpp
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isPrime(int n) {
        if (n <= 1) {
            return false;
        }

        for (int i = 2; i < n; i++) {
            if (n % i == 0) {
                return false;
            }
        }

        return true;
    }
};

int main() {
    Solution solution;
    int n = 29;
    cout << (solution.isPrime(n) ? "true" : "false") << '\n';
    return 0;
}
```

### Complexity Analysis

- **Time Complexity:** `O(n)` - in the worst case, every value from `2` to `n - 1` is checked.
- **Space Complexity:** `O(1)` - no extra data structure is used.

## Optimal Approach: Check Divisors Up to the Square Root

Factors occur in pairs. If `i` divides `n`, then `n / i` also divides `n`.

For example, the factor pairs of `36` are:

```text
1 × 36
2 × 18
3 × 12
4 × 9
6 × 6
```

At least one factor in every pair is less than or equal to `sqrt(n)`. Therefore, it is enough to check divisors only up to `sqrt(n)`.

Instead of calculating `sqrt(n)`, the loop can use `i <= n / i`. This avoids floating-point operations and prevents overflow from multiplying `i * i`.

The check can also skip even divisors:

- `2` is handled separately.
- Every even number greater than `2` is automatically not prime.
- Remaining candidates are checked as odd numbers starting from `3`.

### Algorithm

1. If `n <= 1`, return `false`.
2. If `n == 2`, return `true`.
3. If `n` is even, return `false`.
4. Iterate through odd values of `i` while `i <= n / i`.
5. If `n % i == 0`, return `false`.
6. Return `true` if no divisor is found.

### Key Points

- Checking up to `sqrt(n)` is sufficient because factors occur in pairs.
- `2` is the only even prime number.
- `i * i <= n` is an efficient way to check the square-root limit.

### Dry Run

For `n = 29`:

```text
n <= 1: false
n == 2: false
n is even: false

i = 3: 29 % 3 != 0
i = 5: 29 % 5 != 0
5 <= 29 / 5, next i = 7
7 > 29 / 7, stop

No divisor found
Result: true
```

### Solution

```cpp
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isPrime(int n) {
        if (n <= 1) {
            return false;
        }

        if (n == 2) {
            return true;
        }

        if (n % 2 == 0) {
            return false;
        }

        for (int i = 3; i <= n / i; i += 2) {
            if (n % i == 0) {
                return false;
            }
        }

        return true;
    }
};

int main() {
    Solution solution;
    int n = 29;
    cout << (solution.isPrime(n) ? "true" : "false") << '\n';
    return 0;
}
```

### Complexity Analysis

- **Time Complexity:** `O(sqrt(n))` - only odd divisors up to the square root are checked.
- **Space Complexity:** `O(1)` - no extra data structure is used.

## Pattern
Is Prime Number

## Approach (brute -> better -> optimal)

## Complexity
