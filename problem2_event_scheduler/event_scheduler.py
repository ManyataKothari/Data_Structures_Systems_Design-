"""
Problem 2: Event Scheduler
===========================

ALGORITHM LOGIC — min_rooms_required
--------------------------------------
Think of it like a hotel check-in/check-out desk.

Step 1 — Sort events by START time.
   We process meetings in the order they begin.

Step 2 — Use a Min-Heap (min_heap) to track END times of ongoing meetings.
   The heap always shows us the EARLIEST ending meeting at the top.

Step 3 — For each new meeting:
   - Peek at the heap top (earliest ending meeting).
   - If that meeting has ALREADY ended (end_time <= new meeting's start),
     pop it — the room is free and we REUSE it.
   - Push the new meeting's end time onto the heap.
     (whether we reused a room or opened a new one, we track this meeting's end)

Step 4 — The heap's final size = rooms still occupied = rooms needed.

WHY A MIN-HEAP?
   At each step we only care about ONE question:
   "Has the earliest-ending room freed up yet?"
   A min-heap answers that in O(1) (peek) and updates in O(log n) (push/pop).
   Sorting all end times repeatedly would be O(n²). The heap keeps it O(n log n).

ADJACENT EVENTS (end == start) → NOT an overlap
   e.g., (9,10) and (10,11): the condition is `curr_start < prev_end`,
   so equal times pass through fine.
"""

import heapq


def can_attend_all(events: list[tuple]) -> bool:
    """
    Returns True if one person can attend ALL events with zero overlap.

    Approach:
    - Sort by start time.
    - Walk through consecutive pairs.
    - If any event starts BEFORE the previous one ends → conflict → False.

    Time:  O(n log n)  — dominated by the sort
    Space: O(1)        — no extra structures, sort is in-place
    """
    if not events:
        return True

    events.sort(key=lambda x: x[0])

    for i in range(1, len(events)):
        prev_end = events[i - 1][1]
        curr_start = events[i][0]

        # Strict overlap only: adjacent is fine (10==10 is NOT a conflict)
        if curr_start < prev_end:
            return False

    return True


def min_rooms_required(events: list[tuple]) -> int:
    """
    Returns the minimum number of rooms needed to run all events in parallel.

    Approach: Sort + Min-Heap of active end times.
    See module docstring for full walk-through.

    Time:  O(n log n)  — sort + each event does at most one heap push + one pop
    Space: O(n)        — heap holds at most n end times
    """
    if not events:
        return 0

    events.sort(key=lambda x: x[0])  # sort by start time

    min_heap = []  # stores end times of currently active meetings

    for start, end in events:
        # If the earliest-ending meeting is done, free that room
        if min_heap and min_heap[0] <= start:
            heapq.heappop(min_heap)

        # Assign this meeting to a room (new or reused) and track its end
        heapq.heappush(min_heap, end)

    # Remaining entries = rooms still in use = rooms needed
    return len(min_heap)


def assign_rooms(events: list[tuple]) -> list[dict]:
    """
    BONUS / FUTURE-PROOFING:
    Assigns a specific named room ("Room A", "Room B", ...) to each event.

    Approach:
    - Same min-heap logic, but now the heap stores (end_time, room_name).
    - We keep a pool of free rooms; reuse the earliest-freed one.
    - If no room is free, allocate the next alphabetical room name.

    Returns a list of dicts: [{"event": (start, end), "room": "Room X"}, ...]
    (List instead of dict so duplicate event tuples are handled correctly.)

    Time:  O(n log n)
    Space: O(n)
    """
    if not events:
        return []

    # Sort by start time, preserving original index to stay stable
    indexed = sorted(enumerate(events), key=lambda x: x[1][0])

    # Min-heap: (end_time, room_name)
    active_heap = []

    # Pool of rooms that have become free
    free_rooms = []

    # Counter to generate new room names
    room_counter = [0]

    def _new_room_name():
        name = f"Room {chr(ord('A') + room_counter[0])}"
        room_counter[0] += 1
        return name

    # Result list aligned to original order
    assignment = [None] * len(events)

    for original_idx, (start, end) in indexed:
        # Free up rooms whose meetings have ended
        while active_heap and active_heap[0][0] <= start:
            freed_end, freed_name = heapq.heappop(active_heap)
            heapq.heappush(free_rooms, freed_name)

        # Pick a room: reuse a free one, or open a new one
        if free_rooms:
            room = heapq.heappop(free_rooms)
        else:
            room = _new_room_name()

        assignment[original_idx] = {"event": (start, end), "room": room}
        heapq.heappush(active_heap, (end, room))

    return assignment