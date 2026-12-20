# Space Complexity

## Definition
Space complexity is the total amount of memory an algorithm needs to execute as the input size increases.

## Why do we need it?
- To measure how much memory an algorithm uses.
- To understand the memory efficiency of an algorithm.
- To compare different algorithms based on memory usage.
- To avoid using unnecessary memory.

## Common Space Complexities

| Complexity | Meaning |
|---|---|
| O(1) | Constant Space |
| O(log n) | Logarithmic Space |
| O(n) | Linear Space |
| O(n²) | Quadratic Space |

## Important Notes
- Space complexity measures the memory required by an algorithm.
- It includes memory used by variables, data structures, and function calls.
- Auxiliary space refers to the extra memory used by an algorithm, excluding the input storage itself.
- An algorithm with lower space complexity generally requires less additional memory.

## Example 1: Constant Space - O(1)

```python
a = 10
b = 20
sum = a + b

print(sum)
```

Only a fixed number of variables are used, regardless of input size.

**Space Complexity: O(1)**

## Example 2: Linear Space - O(n)

```python
n = 5
arr = []

for i in range(n):
    arr.append(i)

print(arr)
```

The list grows as the input size increases.

**Space Complexity: O(n)**

## Difference Between Time and Space Complexity

| Time Complexity | Space Complexity |
|---|---|
| Measures the number of operations as input grows. | Measures the memory required as input grows. |
| Focuses on execution efficiency. | Focuses on memory efficiency. |

