## Python Data Structures – Time Complexity Cheat Sheet

**Notation:**  
- `n` = number of elements
- `O(1)` = Constant time
- `O(n)` = Linear time
- `O(log n)` = Logarithmic time
- `O(n log n)` = Linearithmic time

### 1. Python List (`list`)

| Operation | Example | Time Complexity |
|---|---|---|
| Access by index | `arr[i]` | O(1) |
| Update by index | `arr[i] = x` | O(1) |
| Append at end | `arr.append(x)` | O(1)* |
| Remove last element | `arr.pop()` | O(1) |
| Insert at beginning | `arr.insert(0, x)` | O(n) |
| Insert at index | `arr.insert(i, x)` | O(n) |
| Remove by value | `arr.remove(x)` | O(n) |
| Remove by index | `arr.pop(i)` | O(n) |
| Search for element | `x in arr` | O(n) |
| Find index | `arr.index(x)` | O(n) |
| Copy list | `arr.copy()` | O(n) |
| Slice list | `arr[a:b]` | O(k) |
| Sort list | `arr.sort()` | O(n log n) |
| Reverse list | `arr.reverse()` | O(n) |
| Iterate through list | `for x in arr` | O(n) |

### 2. Python Dictionary (`dict`)

| Operation | Example | Average Time Complexity |
|---|---|---|
| Access value | `d[key]` | O(1) |
| Insert key-value | `d[key] = value` | O(1) |
| Update value | `d[key] = value` | O(1) |
| Delete key | `del d[key]` | O(1) |
| Search key | `key in d` | O(1) |
| Get value safely | `d.get(key)` | O(1) |
| Get all keys | `d.keys()` | O(1) |
| Get all values | `d.values()` | O(1) |
| Get all items | `d.items()` | O(1) |
| Copy dictionary | `d.copy()` | O(n) |
| Iterate through dictionary | `for key in d` | O(n) |

### 3. Python Set (`set`)

| Operation | Example | Average Time Complexity |
|---|---|---|
| Add element | `s.add(x)` | O(1) |
| Remove element | `s.remove(x)` | O(1) |
| Remove safely | `s.discard(x)` | O(1) |
| Search element | `x in s` | O(1) |
| Union | `a \| b` | O(len(a) + len(b)) |
| Intersection | `a & b` | O(min(len(a), len(b))) |
| Difference | `a - b` | O(len(a)) |
| Copy set | `s.copy()` | O(n) |
| Iterate through set | `for x in s` | O(n) |

### 4. Python String (`str`)

Strings are immutable in Python, meaning they cannot be changed directly.

| Operation | Example | Time Complexity |
|---|---|---|
| Access character | `s[i]` | O(1) |
| Find length | `len(s)` | O(1) |
| Search substring | `x in s` | O(n) |
| Find substring | `s.find(x)` | O(n × m)* |
| Slice string | `s[a:b]` | O(k) |
| Concatenate strings | `s1 + s2` | O(n + m) |
| Replace substring | `s.replace(a, b)` | O(n + m) approximately |
| Convert to lowercase | `s.lower()` | O(n) |
| Reverse using slicing | `s[::-1]` | O(n) |
| Split string | `s.split()` | O(n) |
| Join strings | `''.join(arr)` | O(total characters) |
| Copy/reference string | `t = s` | O(1) |

### 5. Python Deque (`collections.deque`)

Useful for queues and BFS problems.

| Operation | Example | Time Complexity |
|---|---|---|
| Add at end | `dq.append(x)` | O(1) |
| Add at beginning | `dq.appendleft(x)` | O(1) |
| Remove from end | `dq.pop()` | O(1) |
| Remove from beginning | `dq.popleft()` | O(1) |
| Access first element | `dq[0]` | O(1) |
| Access last element | `dq[-1]` | O(1) |
| Search element | `x in dq` | O(n) |
| Iterate through deque | `for x in dq` | O(n) |

### 6. Python Heap (`heapq`)

Python's `heapq` implements a min-heap using a list.

| Operation | Example | Time Complexity |
|---|---|---|
| Create heap | `heapq.heapify(arr)` | O(n) |
| Insert element | `heapq.heappush(h, x)` | O(log n) |
| Remove smallest | `heapq.heappop(h)` | O(log n) |
| View smallest | `h[0]` | O(1) |
| Push and pop | `heapq.heappushpop(h, x)` | O(log n) |

### Important Things to Remember

1. `list.append()` is **O(1) amortized**, not guaranteed O(1) for every individual append.
2. `list.pop(0)` is **O(n)**. Use `deque.popleft()` for O(1) removal from the beginning.
3. Dictionary and set operations are usually **O(1) average**, but can be O(n) in the worst case.
4. Copying a collection generally takes **O(n)** because its elements must be copied into a new collection.
5. Python strings are immutable. Operations that create modified strings generally take additional time and memory.
6. `dict.keys()`, `dict.values()`, and `dict.items()` return views, so creating those views is O(1). Iterating through them is O(n).

*These are typical complexity estimates. Exact costs can depend on input size, implementation, and the operation.*

