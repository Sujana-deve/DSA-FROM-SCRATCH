## Python Data Structures – Time Complexity Cheat Sheet

**Notation:**
- `n` = number of elements
- `k` = number of elements involved in a slice
- `m` = length of another string or collection
- Average = Expected time under typical conditions
- Worst = Maximum time in the worst case

### 1. Python List (`list`)

| Operation | Example | Average | Worst |
|---|---|---:|---:|
| Access by index | `arr[i]` | O(1) | O(1) |
| Update by index | `arr[i] = x` | O(1) | O(1) |
| Append | `arr.append(x)` | O(1)* | O(n) |
| Remove last | `arr.pop()` | O(1) | O(1) |
| Insert at beginning | `arr.insert(0, x)` | O(n) | O(n) |
| Insert at index | `arr.insert(i, x)` | O(n) | O(n) |
| Remove by value | `arr.remove(x)` | O(n) | O(n) |
| Remove by index | `arr.pop(i)` | O(n) | O(n) |
| Search element | `x in arr` | O(n) | O(n) |
| Find index | `arr.index(x)` | O(n) | O(n) |
| Copy list | `arr.copy()` | O(n) | O(n) |
| Slice list | `arr[a:b]` | O(k) | O(k) |
| Sort list | `arr.sort()` | O(n log n) | O(n log n) |
| Reverse list | `arr.reverse()` | O(n) | O(n) |
| Iterate | `for x in arr` | O(n) | O(n) |

### 2. Python Dictionary (`dict`)

| Operation | Example | Average | Worst |
|---|---|---:|---:|
| Access value | `d[key]` | O(1) | O(n) |
| Insert key-value | `d[key] = value` | O(1) | O(n) |
| Update value | `d[key] = value` | O(1) | O(n) |
| Delete key | `del d[key]` | O(1) | O(n) |
| Search key | `key in d` | O(1) | O(n) |
| Get value | `d.get(key)` | O(1) | O(n) |
| Get keys view | `d.keys()` | O(1) | O(1) |
| Get values view | `d.values()` | O(1) | O(1) |
| Get items view | `d.items()` | O(1) | O(1) |
| Copy dictionary | `d.copy()` | O(n) | O(n) |
| Iterate | `for key in d` | O(n) | O(n) |

### 3. Python Set (`set`)

| Operation | Example | Average | Worst |
|---|---|---:|---:|
| Add element | `s.add(x)` | O(1) | O(n) |
| Remove element | `s.remove(x)` | O(1) | O(n) |
| Remove safely | `s.discard(x)` | O(1) | O(n) |
| Search element | `x in s` | O(1) | O(n) |
| Union | `a \| b` | O(len(a) + len(b)) | O(len(a) + len(b)) |
| Intersection | `a & b` | O(min(len(a), len(b))) | O(len(a) × len(b)) |
| Difference | `a - b` | O(len(a)) | O(len(a) × len(b)) |
| Copy set | `s.copy()` | O(n) | O(n) |
| Iterate | `for x in s` | O(n) | O(n) |

### 4. Python String (`str`)

Strings are immutable in Python.

| Operation | Example | Average | Worst |
|---|---|---:|---:|
| Access character | `s[i]` | O(1) | O(1) |
| Find length | `len(s)` | O(1) | O(1) |
| Search character | `x in s` | O(n) | O(n) |
| Find substring | `s.find(x)` | O(n × m) | O(n × m) |
| Slice string | `s[a:b]` | O(k) | O(k) |
| Concatenate | `s1 + s2` | O(n + m) | O(n + m) |
| Replace | `s.replace(a, b)` | O(n + m) | O(n + m) |
| Lowercase | `s.lower()` | O(n) | O(n) |
| Reverse | `s[::-1]` | O(n) | O(n) |
| Split | `s.split()` | O(n) | O(n) |
| Join | `''.join(arr)` | O(total characters) | O(total characters) |

### 5. Python Deque (`collections.deque`)

Useful for queues and BFS problems.

| Operation | Example | Average | Worst |
|---|---|---:|---:|
| Add at end | `dq.append(x)` | O(1) | O(1) |
| Add at beginning | `dq.appendleft(x)` | O(1) | O(1) |
| Remove from end | `dq.pop()` | O(1) | O(1) |
| Remove from beginning | `dq.popleft()` | O(1) | O(1) |
| Access first | `dq[0]` | O(1) | O(1) |
| Access last | `dq[-1]` | O(1) | O(1) |
| Search element | `x in dq` | O(n) | O(n) |
| Iterate | `for x in dq` | O(n) | O(n) |

### 6. Python Heap (`heapq`)

Python's `heapq` implements a min-heap using a list.

| Operation | Example | Average | Worst |
|---|---|---:|---:|
| Build heap | `heapq.heapify(arr)` | O(n) | O(n) |
| Insert element | `heapq.heappush(h, x)` | O(log n) | O(log n) |
| Remove smallest | `heapq.heappop(h)` | O(log n) | O(log n) |
| View smallest | `h[0]` | O(1) | O(1) |
| Push and pop | `heapq.heappushpop(h, x)` | O(log n) | O(log n) |

### Important Notes

1. `list.append()` is O(1) amortized, but a single append can take O(n) when resizing is needed.
2. Dictionary and set operations are O(1) on average, but can become O(n) in the worst case due to hash collisions.
3. `list.pop(0)` is O(n). Use `deque.popleft()` for O(1).
4. Copying a collection takes O(n).
5. Python strings are immutable, so operations that modify strings create new strings.
6. `dict.keys()`, `dict.values()` and `dict.items()` return views in O(1). Iterating through them takes O(n).

**Remember:** Average-case complexity describes typical performance, while worst-case complexity describes the upper bound for an operation under the stated assumptions.

*These are standard CPython complexity estimates. Exact performance can depend on implementation and input characteristics.*