# Gcd Euclidean Algorithm

- Link: https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/gcd-euclidean-algorithm
- Step: basic-maths
- Difficulty: E
- Tag: H
- Minutes: 14
- Date: 2026-12-20

## Problem
# GCD of Two Numbers Using the Euclidean Algorithm

## Problem Statement

Given two integers `a` and `b`, find their greatest common divisor (GCD).

The GCD is the largest positive integer that divides both numbers exactly.

## Examples

### Example 1

```text
Input: a = 48, b = 18
Output: 6
```

**Explanation:** The common divisors of `48` and `18` are `1`, `2`, `3`, and `6`. The greatest is `6`.

### Example 2

```text
Input: a = 42, b = 56
Output: 14
```

**Explanation:** `14` divides both numbers, and no larger positive divisor exists.

## Brute Force Approach: Check Common Divisors

A common divisor cannot be greater than the smaller of `a` and `b`. Therefore, we can test every integer from `1` to `min(a, b)` and keep the largest value that divides both numbers.

### Algorithm

1. Convert `a` and `b` to their absolute values.
2. If both values are `0`, return `0`.
3. If one value is `0`, return the other value.
4. Initialize `answer` to `1`.
5. Iterate from `i = 1` to `min(a, b)`.
6. If `i` divides both numbers, update `answer` to `i`.
7. Return `answer`.

### Key Points

- The GCD is positive even if the inputs are negative.
- `gcd(0, 0)` is conventionally handled as `0` in programming implementations.

### Dry Run

For `a = 12` and `b = 8`:

| `i` | Divides `12` | Divides `8` | `answer` |
| --- | --- | --- | --- |
| 1 | Yes | Yes | 1 |
| 2 | Yes | Yes | 2 |
| 3 | Yes | No | 2 |
| 4 | Yes | Yes | 4 |
| 5 to 8 | - | - | 4 |

The GCD is `4`.

### Solution

```cpp
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int gcdBruteForce(int a, int b) {
        a = abs(a);
        b = abs(b);

        if (a == 0 && b == 0) {
            return 0;
        }

        if (a == 0) {
            return b;
        }

        if (b == 0) {
            return a;
        }

        int answer = 1;

        for (int i = 1; i <= min(a, b); i++) {
            if (a % i == 0 && b % i == 0) {
                answer = i;
            }
        }

        return answer;
    }
};

int main() {
    int a = 48;
    int b = 18;

    Solution solution;
    cout << solution.gcdBruteForce(a, b) << '\n';
    return 0;
}
```

### Complexity Analysis

- **Time Complexity:** `O(min(a, b))` - every value up to the smaller number is checked.
- **Space Complexity:** `O(1)` - only a constant amount of extra space is used.

## Optimal Approach: Euclidean Remainder Reduction

Repeatedly subtracting `b` from `a` leaves the remainder after removing as many complete copies of `b` as possible. This operation is represented more efficiently using modulo:

```text
gcd(a, b) = gcd(b, a % b)
```

For example:

```text
gcd(48, 18) = gcd(18, 12)
gcd(18, 12) = gcd(12, 6)
gcd(12, 6)  = gcd(6, 0)
```

Therefore, the GCD is `6`.

### Algorithm

1. Convert `a` and `b` to their absolute values.
2. Handle the `gcd(0, 0)` case by returning `0`.
3. While `b != 0`:
   - Store `b` in `temp`.
   - Replace `b` with `a % b`.
   - Replace `a` with `temp`.
4. Return `a`, because it is the last non-zero remainder.

### Dry Run

For `a = 48` and `b = 18`:

| Step | `a` | `b` | `a % b` |
| --- | --- | --- | --- |
| Initial | 48 | 18 | - |
| 1 | 18 | 12 | `48 % 18 = 12` |
| 2 | 12 | 6 | `18 % 12 = 6` |
| 3 | 6 | 0 | `12 % 6 = 0` |

The result is `a = 6`.

### Solution

```cpp
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int gcdEuclidean(int a, int b) {
        a = abs(a);
        b = abs(b);

        if (a == 0 && b == 0) {
            return 0;
        }

        while (b != 0) {
            int remainder = a % b;
            a = b;
            b = remainder;
        }

        return a;
    }
};

int main() {
    int a = 48;
    int b = 18;

    Solution solution;
    cout << solution.gcdEuclidean(a, b) << '\n';
    return 0;
}
```

### Complexity Analysis

- **Time Complexity:** `O(log(min(a, b)))` - the remainder operation makes the values shrink quickly.
- **Space Complexity:** `O(1)` - constant extra space is used.

## Pattern
GCD of 2 Numbers

## Approach (brute -> better -> optimal)

## Complexity
