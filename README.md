# SE Intern Assignment — Data Structures & Systems Design

## Folder Structure

```
se_intern_assignment/
├── main.py                            # Run everything at once
├── discussion_analysis.py             # All 4 discussion answers
├── problem1_lru_cache/
│   └── lru_cache.py                   # Node + LRUCache
├── problem2_event_scheduler/
│   └── event_scheduler.py             # can_attend_all, min_rooms, assign_rooms
└── tests/
    ├── test_lru_cache.py              # 6 tests
    └── test_event_scheduler.py        # 13 tests
```
## How to Run

```bash
# Run the full demo
python main.py

# Run tests
python tests/test_lru_cache.py
python tests/test_event_scheduler.py
```

## Problem 1 — LRU Cache (O(1) for both get & put)

### Key Design Decisions

Two structures work together:

**HashMap (dict)**
- Finds any key instantly in O(1)
- Without it you would scan the whole list each time = O(n). Too slow.

**Doubly Linked List**
- The HEAD side is "most recently used", TAIL side is "least recently used"
- Because each node knows both its `prev` and `next`, you can move any node
  to the front by just rewiring 4 pointers — no scanning, pure O(1)
- Dummy sentinel HEAD/TAIL nodes eliminate all null-check edge cases

Together: HashMap gives us the node instantly, the linked list gives us
O(1) re-ordering. That is why this combo is the classic LRU solution.

### Complexity

| Function           | Time | Space       |
|--------------------|------|-------------|
| get(key)           | O(1) | O(1)        |
| put(key, value)    | O(1) | O(1)        |
| Overall cache size | —    | O(capacity) |


## Problem 2 — Event Scheduler (O(n log n))

### Key Design Decisions

**can_attend_all**
- Sort events by start time, then one pass checking if any event starts
  before the previous one ends
- Adjacent events (end == start) are NOT considered overlaps

**min_rooms_required**
- Think of it like a hotel check-in desk
- Sort meetings by start time, use a min-heap to track the earliest-ending
  active meeting
- For each new meeting: if the earliest-ending room has freed up, reuse it;
  otherwise open a new room
- Heap size at the end = rooms needed

**assign_rooms (bonus)**
- Same heap logic but stores (end_time, room_name) tuples
- A second free-rooms pool holds returned rooms for reuse
- Returns each event with its assigned room name e.g. "Room A", "Room B"

### Complexity

| Function           | Time       | Space |
|--------------------|------------|-------|
| can_attend_all()   | O(n log n) | O(1)  |
| min_rooms_required()| O(n log n)| O(n)  |
| assign_rooms()     | O(n log n) | O(n)  |


## Discussion & Analysis

### Why HashMap + Doubly Linked List for LRU?

- **HashMap alone** — O(1) lookup but no concept of order. Cannot know
  which key was used least recently without scanning everything = O(n).
- **Linked List alone** — tracks order perfectly but finding a specific
  key requires scanning from the start = O(n).
- **Together** — HashMap gives instant lookup, DLL gives instant
  move-to-front and instant eviction from the tail. Best of both.
- Trade-off: keys are stored twice (dict + node), but memory stays
  bounded at O(capacity) since the cache has a fixed size.

### How to Assign Named Rooms (Future Proofing)

Store `(end_time, room_name)` in the heap instead of just end times.
Keep a separate free-rooms pool. When a meeting ends, its room moves
to the pool. For each new meeting, reuse a free room or allocate the
next one ("Room A", "Room B", ...). Same O(n log n) complexity.

### Making LRU Cache Thread-Safe (Concurrency)

Fix 1 — threading.Lock (simplest)
```python
import threading

class ThreadSafeLRUCache(LRUCache):
    def __init__(self, capacity):
        super().__init__(capacity)
        self._lock = threading.Lock()

    def get(self, key):
        with self._lock:
            return super().get(key)

    def put(self, key, value):
        with self._lock:
            return super().put(key, value)
```
Trade-off: only one thread at a time (coarse-grained locking).

Fix 2 — Read-Write Lock
Multiple readers allowed simultaneously; writers get exclusive access.
Better throughput for read-heavy workloads.

Fix 3 — Sharding
Split cache into N shards, each with its own lock. Threads hitting
different shards never block each other. Used in production caches
like Memcached.