# C++ STL for Beginners

- Topic: c-stl
- Link: https://takeuforward.org/blogs/data-structure-and-algorithm/programming-fundamentals/c-stl-for-beginners?source=strivers-a2z-dsa-sheet
- Minutes: 180
- Date: 2026-12-19

# C++ STL for Beginners

> The Standard Template Library = **containers** (store data) + **iterators**
> (mark positions) + **algorithms** (operate on a range). Comparators define
> ordering when an operation needs one.

## Setup boilerplate

```cpp
#include <bits/stdc++.h>   // pulls in all common headers (competitive shortcut)
using namespace std;       // lets us write vector/sort/cout without std::
```

`<bits/stdc++.h>` is GNU-specific; on other compilers include the standard
headers individually (`<vector>`, `<algorithm>`, ...).

STL ranges are **half-open `[first, last)`** — `first` is included, `last` is
the position *just past* the end (never dereference `end()`).

```cpp
vector<int> scores = {40, 20, 40, 30};
sort(scores.begin(), scores.end());         // 20 30 40 40
for (int s : scores) cout << s << ' ';
```

---

## Containers

### pair — group two related values
```cpp
pair<int, string> student = {7, "Asha"};
cout << student.first << ' ' << student.second;        // 7 Asha

pair<pair<int,char>, int> r = {{7, 'B'}, 85};
cout << r.first.second << ' ' << r.second;             // B 85
```
Access: **O(1)**.

### vector — dynamic contiguous array (index from 0)
```cpp
vector<int> m = {72, 85, 91};
m.push_back(95);        // 72 85 91 95
m.front();              // 72
m.back();               // 95
m.at(1);                // 85  (bounds-checked, throws on bad index)
m[1];                   // 85  (no check — index must be valid)
m.size();               // 4

m.insert(m.begin()+1, 80);   // insert before index 1  -> O(N)
m.erase(m.begin());          // erase first element     -> O(N)

m.reserve(100);   // capacity >= 100, size unchanged
m.resize(100);    // size = 100, new ints default to 0
m.clear();        // size = 0, capacity kept
m.swap(other);    // O(1) with default allocator
```
Index/`push_back` = **amortized O(1)** (a single `push_back` can be O(N) when it
grows). Insert/erase in the middle = **O(N)** (elements shift).
Reallocation/erase invalidate iterators at or after that point.

```cpp
for (auto it = m.begin(); it != m.end(); ++it) cout << *it << ' ';
```

### list — doubly linked list
Each element is a separate node linking prev/next. Great when you already hold
an iterator and insert/erase there often.
```cpp
list<int> line = {20};
line.push_front(10);     // 10 20
line.emplace_front(5);   // 5 10 20
line.front();            // 5
```
Insert/erase at a known iterator = **O(1)**; finding a position = **O(N)**.
Sort with the member function: `line.sort();`

### deque — double-ended queue (index access too)
```cpp
deque<int> t = {20, 30};
t.push_front(10);   // 10 20 30
t.push_back(40);    // 10 20 30 40
t.pop_front();      // 20 30 40
```
Both-end ops and indexed reads = **O(1)**. Handy for sliding-window problems.

### string — sequence of characters
```cpp
string name = "Asha";
name[0];            // 'A'
name.size();        // 4
name.push_back('!'); // "Asha!"
name.pop_back();     // "Asha"
```
`'A'` = one char, `"A"` = string literal. Read/append = amortized O(1).

### stack — LIFO (pile of plates)
```cpp
stack<int> s;
s.push(10); s.push(20);
s.top();   // 20   (read latest)
s.pop();   // removes 20, returns nothing
s.top();   // 10
```
Save `top()` before `pop()` if you need the value. Check `empty()` first.
All ops **O(1)**.

### queue — FIFO (ticket line)
```cpp
queue<int> q;
q.push(10); q.emplace(20);
q.front();  // 10   back() -> 20
q.pop();    // serve first
q.front();  // 20
```
All ops **O(1)**.

### priority_queue — heap (ordered by priority)
```cpp
priority_queue<int> maxHeap;                              // largest on top
priority_queue<int, vector<int>, greater<int>> minHeap;  // smallest on top
for (int v : {10, 20, 40}) { maxHeap.push(v); minHeap.push(v); }
maxHeap.top();  // 40     minHeap.top(); // 10
maxHeap.pop();  minHeap.pop();
maxHeap.top();  // 20     minHeap.top(); // 20
```
`top/size/empty` = O(1); push/pop = **O(log N)**. Only the top is guaranteed
ordered, not the whole structure.

### set — unique keys, sorted ascending
```cpp
set<int> sc = {40, 20, 40, 30};   // {20, 30, 40}
auto p = sc.find(30);             // exact value
sc.lower_bound(30);               // first >= 30  -> 30
sc.upper_bound(30);               // first  > 30  -> 40
```
Each returns `end()` when nothing qualifies. Insert/find/erase = **O(log N)**.

### multiset — sorted, keeps duplicates
```cpp
multiset<int> ms = {20, 40, 40, 40};
ms.erase(ms.find(40));   // remove ONE copy (erase by iterator)
ms.count(40);            // 2
ms.erase(40);            // remove ALL copies of 40 (erase by key)
ms.size();               // 1
```
`erase(iterator)` removes one; `erase(key)` removes every match. Count/erase K
matches = O(log N + K).

### unordered_set — hash table, no order
```cpp
unordered_set<int> seen;
seen.insert(7);
seen.count(7);   // 1 if present else 0
seen.erase(7);
```
Insert/lookup/erase = **O(1) average**, O(N) worst case. Use for "seen before?"

### map — unique key -> value, keys sorted
```cpp
map<int,int> marks;
marks.insert({7, 72});
marks.emplace(9, 91);
marks[7] = 85;               // update (or create)
auto p = marks.find(7);
if (p != marks.end()) cout << p->first << ' ' << p->second;  // 7 85
```
⚠ `marks[12]` **creates** key 12 (value 0) if missing; use `find(12)` to check
without inserting. All key ops = **O(log N)**.

### multimap — one key, many values
```cpp
multimap<int,string> clubs = {{7,"Asha"}, {7,"Ravi"}, {9,"Mira"}};
auto g = clubs.equal_range(7);
for (auto it = g.first; it != g.second; ++it) cout << it->second << ' '; // Asha Ravi
```
`equal_range` gives [first, past-last) for a key; missing key -> empty range.

### unordered_map — hash map (frequency counting!)
```cpp
unordered_map<int,int> freq;
for (int s : {40, 20, 40, 30}) ++freq[s];   // [] creates 0 then increments
cout << freq[40];                           // 2
```
Update = **O(1) expected**. The go-to for counting occurrences.

---

## Key algorithms

### Sorting
```cpp
sort(v.begin(), v.end());                 // ascending
sort(v.begin(), v.end(), greater<int>()); // descending
```
**O(N log N)**. A custom comparator returns `a > b` for descending; equal values
MUST compare `false` (so use `>`, never `>=`).

### find / count / accumulate
```cpp
auto pos = find(v.begin(), v.end(), 4);
if (pos != v.end()) cout << pos - v.begin();         // index of first match
count(v.begin(), v.end(), 4);                         // how many 4s
accumulate(v.begin(), v.end(), 0LL);                  // sum (0LL = long long)
min_element(v.begin(), v.end());  // iterator to min (end() if empty)
max_element(v.begin(), v.end());
```
All **O(N)**, O(1) space. `0LL` avoids int overflow on large sums.

### Binary search (needs sorted range)
```cpp
binary_search(v.begin(), v.end(), x);          // true / false
auto first = lower_bound(v.begin(), v.end(), 4); // first >= 4
auto after = upper_bound(v.begin(), v.end(), 4); // first  > 4
cout << after - first;                           // count of 4s
```
Each search = **O(log N)**. For set/map use member versions: `s.lower_bound(x)`.

### reverse / next_permutation
```cpp
reverse(s.begin(), s.end());          // "CAB" -> "BAC"
next_permutation(v.begin(), v.end()); // next arrangement; false after last
```
Start from sorted order to visit every permutation. Both O(N) worst case.

### Removing duplicates / values (erase–remove idiom)
```cpp
sort(v.begin(), v.end());                       // 20 20 30 40 40
auto ne = unique(v.begin(), v.end());           // keep 1 per adjacent group
v.erase(ne, v.end());                           // 20 30 40

auto nr = remove(v.begin(), v.end(), 4);        // drop all 4s to the back
v.erase(nr, v.end());
```
`unique`/`remove` only reorder + return the new logical end — you must `erase`
the tail. O(N), or O(N log N) if the sort is needed first.

### fill / iota / partial_sum
```cpp
fill(v.begin(), v.end(), 0);          // same value everywhere
iota(v.begin(), v.end(), 1);          // 1, 2, 3, ...
vector<int> totals(v.size());
partial_sum(v.begin(), v.end(), totals.begin());  // prefix sums: 2 6 14
```

### Math helpers (C++17)
```cpp
gcd(12, 18);   // 6
lcm(12, 18);   // 36
pow(2.0, 3.0); // 8.0  (floating point!)
1LL * x * x;   // exact integer square (stays in long long)
```

### transform / for_each
```cpp
transform(src.begin(), src.end(), dst.begin(), fn); // write fn(x) to dst
for_each(v.begin(), v.end(), fn);                    // run fn(x) on each
```

---

## Choosing a container (cheat sheet)

| Need | Use |
| ---- | --- |
| Index access, grow at end | `vector` |
| Insert/remove at both ends | `deque` |
| LIFO / FIFO | `stack` / `queue` |
| Always get max/min fast | `priority_queue` |
| Unique + sorted | `set` (dups: `multiset`) |
| Unique, order doesn't matter, fast lookup | `unordered_set` |
| Key→value, sorted keys | `map` (dups: `multimap`) |
| Key→value, fastest lookup / counting | `unordered_map` |

Pick by: access order, duplicate handling, and the most frequent operation.
Ordered containers = O(log N); hash containers = O(1) average / O(N) worst.
