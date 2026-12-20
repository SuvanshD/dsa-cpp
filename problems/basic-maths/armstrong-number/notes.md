# Armstrong Number

- Link: https://takeuforward.org/blogs/data-structure-and-algorithm/maths-and-number-theory/armstrong-number
- Step: basic-maths
- Difficulty: E
- Tag: I
- Minutes: 3
- Date: 2026-12-20

## Problem
# Check Whether a Number Is an Armstrong Number

## Problem Statement

Given an integer `n`, determine whether it is an Armstrong number.

An Armstrong number is equal to the sum of its digits, with each digit raised to the power of the total number of digits.

## Examples

### Example 1

```text
Input: n = 153
Output: true
```

**Explanation:** `153` has 3 digits:

```text
1^3 + 5^3 + 3^3 = 1 + 125 + 27 = 153
```

Therefore, `153` is an Armstrong number.

### Example 2

```text
Input: n = 123
Output: false
```

**Explanation:** `123` has 3 digits:

```text
1^3 + 2^3 + 3^3 = 1 + 8 + 27 = 36
```

Since `36 != 123`, `123` is not an Armstrong number.

## Direct Digit-Power Approach

The digit count is the key to this problem. Once it is known, extract each digit, raise it to that power, and add the result to a running sum.

Finally, compare the sum with the original number.

### Algorithm

1. If `n` is negative, return `false`.
2. Store `n` in `original` because `n` will be modified while extracting digits.
3. Count the number of digits in `n`.
4. Initialize `sum` to `0`.
5. Repeatedly extract the last digit using `n % 10`.
6. Calculate `digit^digits` and add it to `sum`.
7. Remove the last digit using `n /= 10`.
8. Compare `sum` with `original`.

### Key Points

- Negative numbers are not Armstrong numbers in the standard definition.
- `0` is an Armstrong number because it has one digit and `0^1 = 0`.
- Every non-negative single-digit number is an Armstrong number.

### Dry Run

For `n = 153`:

| `n` | Digit | Digit^3 | `sum` |
| --- | --- | --- | --- |
| 153 | 3 | 27 | 27 |
| 15 | 5 | 125 | 152 |
| 1 | 1 | 1 | 153 |
| 0 | - | - | 153 |

```text
sum == original
153 == 153
Result: true
```

### Solution

```cpp
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isArmstrong(int n) {
        if (n < 0) {
            return false;
        }

        int original = n;
        int temp = n;
        int digits = 0;

        do {
            digits++;
            temp /= 10;
        } while (temp > 0);

        temp = n;
        int sum = 0;

        while (temp > 0) {
            int digit = temp % 10;
            int powerValue = 1;

            for (int i = 0; i < digits; i++) {
                powerValue *= digit;
            }

            sum += powerValue;
            temp /= 10;
        }

        return sum == original;
    }
};

int main() {
    int n = 153;
    Solution obj;
    cout << (obj.isArmstrong(n) ? "true" : "false") << endl;
    return 0;
}
```

### Complexity Analysis

- **Time Complexity:** `O(d * d)` - for `d` digits, each digit power requires `d` multiplications.
- **Space Complexity:** `O(1)` - only a few variables are used.

## Binary Exponentiation Approach

The definition remains the same, but each digit power can be calculated faster using binary exponentiation.

Instead of multiplying the digit `d` times, binary exponentiation uses the binary representation of the exponent and roughly halves the exponent in each step.

### Algorithm

1. If `n` is negative, return `false`.
2. Store the original value and count the number of digits.
3. Initialize `sum` to `0`.
4. Extract each digit one by one.
5. Calculate `digit^digits` using binary exponentiation:
   - Initialize `result = 1`.
   - If the current exponent bit is `1`, multiply `result` by `base`.
   - Square `base`.
   - Divide the exponent by `2`.
6. Add each powered digit to `sum`.
7. Return `true` if `sum == original`; otherwise, return `false`.

### Binary Exponentiation Function

```cpp
int fastPower(int base, int exponent) {
    int result = 1;

    while (exponent > 0) {
        if (exponent & 1) {
            result *= base;
        }

        base *= base;
        exponent >>= 1;
    }

    return result;
}
```

### Solution

```cpp
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isArmstrong(int n) {
        if (n < 0) {
            return false;
        }

        int original = n;
        int temp = n;
        int digits = 0;

        do {
            digits++;
            temp /= 10;
        } while (temp > 0);

        int sum = 0;
        temp = n;

        while (temp > 0) {
            int digit = temp % 10;
            sum += fastPower(digit, digits);
            temp /= 10;
        }

        return sum == original;
    }

private:
    int fastPower(int base, int exponent) {
        int result = 1;

        while (exponent > 0) {
            if (exponent & 1) {
                result *= base;
            }

            base *= base;
            exponent >>= 1;
        }

        return result;
    }
};

int main() {
    Solution solution;
    int n = 9474;
    cout << (solution.isArmstrong(n) ? "true" : "false") << '\n';
    return 0;
}
```

### Complexity Analysis

- **Time Complexity:** `O(d log d)` - one power calculation takes `O(log d)` for each of `d` digits.
- **Space Complexity:** `O(1)` - only a constant amount of extra space is used.

## Pattern
Check Armstrong Number

## Approach (brute -> better -> optimal)

## Complexity
