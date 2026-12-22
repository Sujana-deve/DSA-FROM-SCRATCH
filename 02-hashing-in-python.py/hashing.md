# Hashing in Python

## What is Hashing?

Hashing is a technique used to **store, find, and manage data efficiently**.

It helps us quickly check whether an element exists and keep track of how many times an element appears.

In Python, hashing is commonly used through **dictionaries (`dict`) and sets (`set`)**.

## Why Do We Need Hashing?

Imagine you have a list:

```python
nums = [1, 2, 3, 2, 4, 1, 2]
```

If you want to count how many times each number appears, you could check every element repeatedly. But that can take extra time.

With hashing, we can store each number along with its frequency:

```python
nums = [1, 2, 3, 2, 4, 1, 2]

freq = {}

for num in nums:
    freq[num] = freq.get(num, 0) + 1

print(freq)
```

**Output:**
```python
{1: 2, 2: 3, 3: 1, 4: 1}
```

Here, the dictionary stores each unique number as a key and its frequency as the value.

## Important Things to Know

- **Dictionary (`dict`):** Stores data in key-value pairs. Useful for frequency counting and fast lookups.
- **Set (`set`):** Stores unique elements. Useful for removing duplicates and checking whether an element exists.
- **Hashing:** Uses a hash function to help locate where data is stored.
- **Average Time Complexity:** Dictionary and set lookups, insertions, and deletions are usually `O(1)`.
- **Worst-case Time Complexity:** These operations can take `O(n)` in rare cases.
- **Space Complexity:** Hashing requires extra memory to store the data.

## When Should We Use Hashing?

Hashing is especially useful when solving problems involving:

- Counting the frequency of elements.
- Finding duplicate or unique elements.
- Checking whether an element exists.
- Finding elements that appear only once.
- Solving problems like Two Sum.

## Key Takeaway

Hashing helps us avoid repeatedly searching through an entire collection by storing information in a structure that supports fast lookups.

**Remember:** Use a dictionary when you need to store values with their frequencies or other information, and use a set when you only need to keep track of unique elements.