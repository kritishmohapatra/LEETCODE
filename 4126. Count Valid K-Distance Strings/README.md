# 4126. Count Valid K-Distance Strings

### Difficulty: Medium

## Description
You are given two integers n and k.

A string s of length n consisting of lowercase English letters is valid if s[i] and s[i + k] are different for every index 0 <= i < n - k.
Return the number of valid strings of length n, modulo 109 + 7.

 
Example 1:


Input: n = 3, k = 1

Output: 16250

Explanation:


	At index 0, we can have 26 options, from 'a' to 'z'.
	At index 1, we can have 25 options, from 'a' to 'z' except the character at index 0.
	At index 2, we can have 25 options, from 'a' to 'z' except the character at index 1.
	The total number of valid strings is 26 * 25 * 25 = 16250.



Example 2:


Input: n = 3, k = 2

Output: 16900

Explanation:


	At index 0, we can have 26 options, from 'a' to 'z'.
	At index 1, we can have 26 options, from 'a' to 'z'.
	At index 2, we can have 25 options since it must be different from the character at index 0.
	The total number of valid strings is 26 * 26 * 25 = 16900.



 
Constraints:


	2 <= n <= 105
	1 <= k < n

## Submission Details
- **Status**: Accepted
- **Runtime**: 2
- **Memory**: 18908000
- **Language**: python3

## Code
```python3
class Solution(object):
    def countValidStrings(self, n, k):
        MOD = 10**9 + 7

        if k >= n:
            return pow(26, n, MOD)

        return (pow(26, k, MOD) * pow(25, n-k, MOD)) % MOD
```
