# Factorial Of A Number

- Link: https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/factorial-of-a-number
- Step: basic-maths
- Difficulty: E
- Tag: I
- Minutes: 9
- Date: 2026-12-20

## Problem
# Factorial of a Number

## Problem Statement

Given a non-negative integer `n`, find its factorial.

The factorial of `n`, written as `n!`, is the product of all positive integers less than or equal to `n`:

```text
n! = n × (n - 1) × (n - 2) × ... × 2 × 1
```

By definition, `0! = 1`.

## Examples

### Example 1

```text
Input: n = 5
Output: 120
```

**Explanation:** `5! = 5 × 4 × 3 × 2 × 1 = 120`.

### Example 2

```text
Input: n = 0
Output: 1
```

**Explanation:** The factorial of `0` is defined as `1`.

## Iterative Multiplication Approach

Start with `fact = 1`, then multiply it by each integer from `2` through `n`.

For `n = 5`, the process is:

```text
fact = 1
fact = 1 × 2 = 2
fact = 2 × 3 = 6
fact = 6 × 4 = 24
fact = 24 × 5 = 120
```

For `n = 0`, the loop does not run, so `fact` remains `1`.

## Algorithm

1. Initialize `fact` to `1`.
2. Iterate from `i = 2` to `n`.
3. Multiply `fact` by `i` during each iteration.
4. Return `fact`.

## Key Points

- `0! = 1`.
- Factorial is defined only for non-negative integers.
- Factorial values grow quickly and may overflow fixed-width integer types.

## Dry Run

For `n = 5`:

| `i` | `fact` |
| --- | --- |
| Initial | 1 |
| 2 | 2 |
| 3 | 6 |
| 4 | 24 |
| 5 | 120 |

The final value is `120`.

## Solution

```cpp
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    long long factorial(int n) {
        long long fact = 1;

        for (int i = 2; i <= n; i++) {
            fact *= i;
        }

        return fact;
    }
};

int main() {
    int n = 5;

    Solution solution;
    cout << solution.factorial(n) << '\n';

    return 0;
}
```

## Complexity Analysis

- **Time Complexity:** `O(n)` - every integer from `2` to `n` is processed once.
- **Space Complexity:** `O(1)` - the solution uses only a constant amount of extra space.

## Pattern
Factorial of a Number

## Approach (brute -> better -> optimal)

## Complexity
