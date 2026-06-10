"""
Final Discussion & Analysis
============================
Answers to the four discussion questions.
"""

DISCUSSION = """
═══════════════════════════════════════════════════════════════
 FINAL DISCUSSION & ANALYSIS
═══════════════════════════════════════════════════════════════

────────────────────────────────────────────────────────────────
1. TIME & SPACE COMPLEXITY
────────────────────────────────────────────────────────────────

PROBLEM 1 — LRU Cache
┌─────────────────────┬────────────┬────────────┐
│ Function            │ Time       │ Space      │
├─────────────────────┼────────────┼────────────┤
│ get(key)            │ O(1)       │ O(1)       │
│ put(key, value)     │ O(1)       │ O(1)*      │
│ _remove(node)       │ O(1)       │ O(1)       │
│ _insert_at_front()  │ O(1)       │ O(1)       │
│ Overall cache space │ —          │ O(capacity)│
└─────────────────────┴────────────┴────────────┘
* put() is O(1) amortised — eviction is also O(1) because the
  LRU node is always at tail.prev.

PROBLEM 2 — Event Scheduler
┌──────────────────────┬────────────┬────────────┐
│ Function             │ Time       │ Space      │
├──────────────────────┼────────────┼────────────┤
│ can_attend_all()     │ O(n log n) │ O(1)*      │
│ min_rooms_required() │ O(n log n) │ O(n)       │
│ assign_rooms()       │ O(n log n) │ O(n)       │
└──────────────────────┴────────────┴────────────┘
* O(1) extra space — sorting is in-place (Python's Timsort).
  All three functions are dominated by the initial sort step.
  Heap operations are O(log n) each, n times → O(n log n) total.


────────────────────────────────────────────────────────────────
2. TRADE-OFFS — HashMap + Doubly Linked List
────────────────────────────────────────────────────────────────

Why not just a HashMap?
  A plain dict gives O(1) lookup, but has no concept of ORDER.
  We can't know which key was used least recently without
  scanning everything — that would be O(n) per operation.

Why not just a Linked List?
  A list tracks order perfectly (head = newest, tail = oldest),
  but finding a specific key requires scanning from the start —
  again O(n).

Together they cover each other's blind spot:
  ✔ HashMap  → instant key-to-node lookup    (O(1) find)
  ✔ DLL      → instant order update          (O(1) move-to-front)
  ✔ DLL tail → instant eviction of oldest    (O(1) delete)

The trade-off is memory: we store each key twice (in the dict
AND in the node). That's acceptable because the cache has a
fixed capacity, so memory stays bounded at O(capacity).

Alternatives considered:
  • OrderedDict (Python built-in): works, but it's essentially
    the same combo under the hood — less transparent for an
    interview setting.
  • Array/list: O(n) shifting on every access. Ruled out.


────────────────────────────────────────────────────────────────
3. FUTURE-PROOFING — Assigning Named Rooms
────────────────────────────────────────────────────────────────

See assign_rooms() in event_scheduler.py for the full
implementation. Key changes from min_rooms_required():

  1. The heap stores (end_time, room_name) tuples instead of
     just end times.

  2. A separate free_rooms pool (also a min-heap, so we always
     reuse the earliest-freed room) holds rooms that have
     become available.

  3. When a meeting ends:
       → its room name moves from active_heap → free_rooms.
  4. For each new meeting:
       → pop from free_rooms if available (reuse),
       → otherwise generate the next name ("Room A", "Room B"…).

  5. Return a dict: {(start, end): "Room X"} so every event
     carries its assigned room.

  This keeps the same O(n log n) complexity. In production you
  would swap the letter-based naming for real room IDs from a
  database.


────────────────────────────────────────────────────────────────
4. CONCURRENCY — Making LRU Cache Thread-Safe
────────────────────────────────────────────────────────────────

The Problem
  If two threads call get() and put() simultaneously, they can
  corrupt the doubly-linked-list pointers (race condition).
  Example: Thread A is in the middle of _remove() when Thread B
  also calls _insert_at_front() on a neighbouring node.

Fix 1 — threading.Lock (simplest, correct for most cases)
  Wrap the entire get() and put() body in a lock:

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

  Trade-off: simple and correct, but only ONE thread can access
  the cache at a time (coarse-grained locking).

Fix 2 — Read-Write Lock (RWLock)
  Reads (get) can be concurrent as long as no write (put) is
  happening. A RWLock allows multiple simultaneous readers but
  gives writers exclusive access. Improves throughput in
  read-heavy workloads.

Fix 3 — Sharding
  Split the cache into N independent shards (each with its own
  lock). Key is mapped to a shard via hash(key) % N. Threads
  hitting different shards never block each other. This is how
  production caches (e.g. Memcached, ConcurrentHashMap in Java)
  scale to high concurrency.

Fix 4 — Lock-free structures (advanced)
  Use atomic compare-and-swap (CAS) operations to update
  pointers without locks. Extremely complex to implement
  correctly in Python but common in lower-level languages.

For a typical interview / intern-level answer, Fix 1 (Lock) +
mentioning Fix 2 (RWLock) is the sweet spot.
"""

if __name__ == "__main__":
    print(DISCUSSION)