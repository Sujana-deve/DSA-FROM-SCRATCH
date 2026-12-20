# Time Complexity

## Definition
Time complexity is the amount of time an algorithm takes to execute as the input size increases.

## Why do we need it?
- To measure algorithm efficiency.
- To compare different algorithms.
- To understand how an algorithm performs with large inputs.

## Common Time Complexities

| Complexity | Meaning |
|---|---|
| O(1) | Constant |
| O(log n) | Logarithmic |
| O(n) | Linear |
| O(n²) | Quadratic |

## Important Note
Time complexity does not measure the actual execution time in seconds. It describes how the number of operations grows with input size.

## Example
```python
for i in range(n):
    print(i)
```

Time Complexity: O(n)