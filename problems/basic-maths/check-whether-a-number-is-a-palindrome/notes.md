# Check Whether A Number Is A Palindrome

- Link: https://takeuforward.org/blogs/data-structure-and-algorithm/strings/check-whether-a-number-is-a-palindrome
- Step: basic-maths
- Difficulty: E
- Tag: I
- Minutes: 3
- Date: 2026-12-20

## Problem
# Check Whether a Number Is a Palindrome

## Maths | String | Two Pointer | Stack

Given an integer `n`, check whether it is a palindrome number or not.

A palindrome number stays the same even after its digits are reversed.

## Examples

### Example 1

```text
Input: n = 121
Output: true
```

**Explanation:** Reading `121` from both sides gives the same number.

### Example 2

```text
Input: n = 10
Output: false
```

**Explanation:** Reversing `10` gives `01`, which is not the same as `10`.

---

## Brute Force Approach

A palindrome number follows the same pattern as a palindrome word. The digit at the beginning should match the digit at the end, then the next digit from the left should match the next digit from the right, and this checking keeps moving inward.

That observation naturally suggests converting the number into a string. Once the digits are available as characters, comparing the outer pairs becomes simple and direct.

A small edge case appears before that. Negative numbers are not palindrome numbers in the standard version of this problem because the minus sign appears only on the left side and has no matching character on the right side.

### Algorithm

1. Check whether the number is negative. A minus sign breaks the mirror pattern, so the number cannot read the same from both directions.
2. Convert the number into a string. This helps access digits from both ends easily without repeatedly extracting digits using division and modulo.
3. Keep one pointer at the start of the string and another at the end. These pointers mark the two digits that should match if the number is truly a palindrome.
4. Compare the digits at both pointers. If they are different, return `false` immediately because one mismatch is enough to prove that the number is not a palindrome.
5. If the digits match, move the left pointer one step to the right and the right pointer one step to the left.
6. Repeat this process until the pointers meet or cross. At that point, every pair has already been checked.

### Dry Run

```text
n = 121

left  = 0  right = 2  s[left] = 1  s[right] = 1  match
left  = 1  right = 1  loop ends

Result: true
```

### Solution

```cpp
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isPalindrome(int n) {
        if (n < 0) {
            return false;
        }

        string s = to_string(n);
        int left = 0;
        int right = static_cast<int>(s.size()) - 1;

        while (left < right) {
            if (s[left] != s[right]) {
                return false;
            }

            left++;
            right--;
        }

        return true;
    }
};

int main() {
    Solution sol;
    cout << (sol.isPalindrome(121) ? "true" : "false") << endl;
    return 0;
}
```

### Complexity Analysis

- **Time Complexity:** `O(log10 n)` because every digit is checked at most once.
- **Space Complexity:** `O(log10 n)` because the number is stored as a string.

---

## Better Approach

A number is a palindrome if it reads the same from left to right and right to left. Instead of converting the number into a string, we can mathematically reverse the digits and compare the reversed number with the original.

### Algorithm

1. Store `original = n`. It is needed after `n` is modified.
2. Initialize `reverse = 0`. This will store the reversed number.
3. While `n > 0`:
   - Extract the last digit using `n % 10`.
   - Add the digit to `reverse`.
   - Remove the last digit using `n /= 10`.
4. Compare `reverse` with `original`. Equality means the number is identical to its reverse.
5. Handle negative numbers separately because they cannot be palindromes.

### Dry Run

```text
n = 121, original = 121, reverse = 0

digit = 1  reverse = 1   n = 12
digit = 2  reverse = 12  n = 1
digit = 1  reverse = 121 n = 0

reverse == original
Result: true
```

### Solution

```cpp
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isPalindrome(int n) {
        if (n < 0) {
            return false;
        }

        int original = n;
        long long reverse = 0;

        while (n > 0) {
            int digit = n % 10;
            reverse = reverse * 10 + digit;
            n /= 10;
        }

        return reverse == original;
    }
};

int main() {
    Solution sol;
    cout << sol.isPalindrome(121) << endl;
    return 0;
}
```

### Complexity Analysis

- **Time Complexity:** `O(log10 n)` because the number of digits processed depends on the number of digits in the number.
- **Space Complexity:** `O(1)` because only a few variables are used.

---

## Optimal Approach

The key observation is that a palindrome matches from both ends.

Instead of reversing the full number, only the last half of the digits can be reversed and compared with the first half. Once the reversed half becomes greater than or equal to the remaining half, enough digits have already been processed.

This explains two important edge cases:

- Any negative number is not a palindrome because of the minus sign.
- Any number ending in `0` cannot be a palindrome unless the number itself is `0`, because a palindrome cannot start with `0`.

### Algorithm

1. Return `false` if the number is negative.
2. Return `false` if the number ends with `0` but is not `0`.
3. Initialize `reversedHalf` to `0`.
4. Build the reversed second half of the number.
5. In each step, take the last digit from `n` and add it to `reversedHalf`.
6. Remove that last digit from `n`, leaving the remaining first half.
7. Stop when `n` becomes smaller than or equal to `reversedHalf`.
8. Compare both halves. For odd-length numbers, ignore the middle digit by dividing `reversedHalf` by `10`.

### Key Points

- `0` is a palindrome.
- Negative numbers are not treated as palindromes in the standard version of this problem.
- For odd-length numbers such as `121`, the middle digit can be ignored during the final comparison.

### Dry Run

```text
n = 121, reversedHalf = 0

n > reversedHalf
reversedHalf = 1  n = 12

12 > 1
reversedHalf = 12 n = 1

Now n <= reversedHalf
Ignore the middle digit: reversedHalf / 10 = 1

n == reversedHalf / 10
Result: true
```

### Solution

```cpp
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isPalindrome(int n) {
        if (n < 0 || (n % 10 == 0 && n != 0)) {
            return false;
        }

        int reversedHalf = 0;

        while (n > reversedHalf) {
            reversedHalf = reversedHalf * 10 + n % 10;
            n /= 10;
        }

        return n == reversedHalf || n == reversedHalf / 10;
    }
};

int main() {
    int n = 121;
    Solution obj;
    cout << (obj.isPalindrome(n) ? "true" : "false") << "\n";
    return 0;
}
```

### Complexity Analysis

- **Time Complexity:** `O(log10 n)` because the number of digits processed depends on the number of digits in the number.
- **Space Complexity:** `O(1)` because only a few variables are used.

## Pattern
Check Whether Number is Palindrome

## Approach (brute -> better -> optimal)

## Complexity
