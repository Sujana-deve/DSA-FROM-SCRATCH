# Functions and Recursion in Python

## 1. What is a Function?

A **function** is a reusable block of code that performs a specific task. We define it once and call it whenever needed, instead of writing the same code repeatedly.

### Example

```python
def add(a, b):
    return a + b

result = add(5, 3)
print(result)
```

**Output:**
```text
8
```

### Important Points
- `def` is used to define a function.
- Parameters are variables defined inside the function.
- Arguments are values passed during a function call.
- `return` sends the result back to the caller.
- Functions help with code reusability and organization.

---

## 2. What is Recursion?

**Recursion is a programming technique in which a function calls itself to solve a problem.**

A recursive function has two important parts:

1. **Base Case:** The condition that stops the recursive calls.
2. **Recursive Case:** The part where the function calls itself.

### Example: Print Your Name 4 Times

```python
def func(count):

    # Base Case
    if count == 4:
        return

    print("sujana sharma")
    count += 1

    # Recursive Call
    func(count)


func(0)
```

**Output:**
```text
sujana sharma
sujana sharma
sujana sharma
sujana sharma
```

Here:
- `count = 0` initializes the counter.
- `count += 1` increases the counter after each print.
- When `count == 4`, the base case stops recursion.

---

## 3. Types of Recursion Based on Parameters and Return Values

Recursion can be implemented in different ways depending on how we pass information and get results back.

### A. Recursion with Parameters

**In recursion with parameters, we pass values as arguments during every recursive call to keep track of the problem's progress.**

The function uses these parameters to perform operations as recursion continues.

### Example: Print Numbers from 1 to 5

```python
def print_numbers(i, n):

    if i > n:
        return

    print(i)

    # Pass updated parameter
    print_numbers(i + 1, n)


print_numbers(1, 5)
```

**Output:**
```text
1
2
3
4
5
```

Here:
- `i` represents the current number.
- `n` represents the final number.
- `i + 1` moves towards the base case.
- When `i > n`, recursion stops.

### Important Points

- Parameters carry information from one recursive call to another.
- Updated values are passed during each recursive call.
- The base case prevents infinite recursion.
- Parameters can be used to track counters, indexes, sums, and other values.

---

## 4. Types of Recursion

### A. Head Recursion

**Head recursion is when the recursive call happens before the main operation inside the function.**

The operation is performed while the recursive calls return.

```python
def func(count):

    if count == 5:
        return

    count += 1

    # Recursive call first
    func(count)

    # Operation after recursive call
    print("sujana sharma")


func(0)
```

**Output:**
```text
sujana sharma
sujana sharma
sujana sharma
sujana sharma
```

**Remember:** Head recursion performs the operation while coming back from the recursive calls.

### B. Tail Recursion

**Tail recursion is when the recursive call is the last operation performed inside the function.**

The operation happens before the next recursive call.

```python
def func(count):

    if count == 4:
        return

    print("sujana sharma")

    count += 1

    # Recursive call last
    func(count)


func(0)
```

**Output:**
```text
sujana sharma
sujana sharma
sujana sharma
sujana sharma
```

**Remember:** Tail recursion performs the operation before going deeper into the recursive calls.

---

## 5. Head Recursion vs Tail Recursion

| Head Recursion | Tail Recursion |
|---|---|
| Recursive call happens first. | Recursive call happens last. |
| Operation happens after the recursive call. | Operation happens before the recursive call. |
| Work is performed while returning. | Work is performed while going deeper. |
| Output may appear in reverse order. | Output may appear in forward order. |

---

## 6. Time and Space Complexity

Let `N` represent the number of recursive steps.

### Time Complexity: O(N)

Each recursive call performs a constant amount of work, and the function makes N calls before reaching the base case.

### Auxiliary Space Complexity: O(N)

Every recursive call is stored in the call stack until it finishes.

| Complexity | Head Recursion | Tail Recursion |
|---|---|---|
| Time | O(N) | O(N) |
| Auxiliary Space | O(N) | O(N) |

**Important Python Note:** Python does not support Tail Call Optimization (TCO). Therefore, tail recursion also uses O(N) call stack space in Python.

---

## Key Takeaways

- A function is a reusable block of code.
- Recursion is a function calling itself.
- Every recursive function needs a base case.
- Recursion with parameters passes updated values between recursive calls.
- Head recursion performs its operation after the recursive call.
- Tail recursion performs its operation before the recursive call.
- Both head and tail recursion have O(N) time and O(N) auxiliary space in our examples.
- Python does not perform tail call optimization.

**Tip:** Always trace recursive calls on paper to understand when the function goes deeper and when it starts returning. This makes recursion much easier to understand!
#referring to this after completion of coding practice is more efficient :