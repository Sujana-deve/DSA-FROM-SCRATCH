## Types of Recursion: Parameterized and Functional Recursion

Both techniques can be used to solve problems like calculating the sum of the first `n` natural numbers.

### 1. Parameterized Recursion

In parameterized recursion, we pass the current result (such as the sum) as a parameter during each recursive call.

**Example: Sum of first N natural numbers**

```python
def func(total, i, n):
    if i > n:
        print(total)
        return

    func(total + i, i + 1, n)

n = int(input("Enter n: "))
func(0, 1, n)
```

Here, `total` keeps track of the accumulated sum and gets updated with every recursive call.

### 2. Functional Recursion

In functional recursion, each recursive call returns a value, and the current call uses that returned value to calculate its result.

**Example: Sum of first N natural numbers**

```python
def func(n):
    if n == 1:
        return 1

    return n + func(n - 1)

n = int(input("Enter n: "))
print(func(n))
```

Here, each function call returns a value, and the results are added together while the recursion returns.

### Difference Between Them

| Parameterized Recursion | Functional Recursion |
|---|---|
| Passes the accumulated result as a parameter. | Returns a result from each recursive call. |
| Updates the result before the next call. | Combines results while returning. |
| Prints the final result in the base case (in this example). | Returns the final result to the caller. |

### Time and Space Complexity

For both examples:

- **Time Complexity:** O(N)
- **Auxiliary Space Complexity:** O(N), due to the recursion call stack.

**Remember:** Parameterized recursion carries the answer forward, while functional recursion builds the answer through returned values.