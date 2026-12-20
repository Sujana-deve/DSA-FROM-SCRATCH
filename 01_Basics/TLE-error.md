# Time Limit Exceeded (TLE)

## Definition
Time Limit Exceeded (TLE) is an error that occurs when a program takes more time to execute than the time limit allowed by the coding platform.

In simple words, **our code is taking too long to run.**

## Why does TLE happen?
- Using inefficient algorithms.
- Using too many nested loops.
- Performing unnecessary operations.
- Having high time complexity for large inputs.

## Understanding the 10⁸ Rule

In competitive programming, we generally assume:

**1 second ≈ 10⁸ (100 million) basic operations.**

This is a rough estimation used to check whether an algorithm might finish within the given time limit.

### Example 1: O(n)

Suppose:
- n = 10⁸
- Time complexity = O(n)

Total operations ≈ 10⁸.

So, it may take approximately 1 second.

### Example 2: O(n²)

Suppose:
- Time complexity = O(n²)
- Constraint: 1 < n < 10⁵

Taking the maximum input size:

n = 10⁵

Total operations:

n² = (10⁵)² = 10¹⁰

If 10⁸ operations take approximately 1 second:

10¹⁰ / 10⁸ = 100 seconds.

So, the algorithm may take approximately 100 seconds and is likely to get TLE if the time limit is 1 second.

## General Rule of Thumb

| Time Complexity | Typical Performance |
|---|---|
| O(1) | Very Fast |
| O(log n) | Very Fast |
| O(n) | Fast |
| O(n log n) | Generally Efficient |
| O(n²) | Can be Slow |
| O(n³) | Usually Very Slow |

## How to Avoid TLE?
- Choose efficient algorithms.
- Reduce unnecessary loops.
- Optimize your code.
- Understand time complexity before submitting.

## Important Notes
- TLE does not necessarily mean your answer is wrong. Your logic might be correct, but your code is too slow.
- Python may execute some operations slower than C++, so language speed should also be considered.
- The 10⁸ rule is only an approximation. Actual execution time depends on the language, hardware, and type of operations.