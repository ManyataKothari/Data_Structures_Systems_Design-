"""
main.py — Run demos for both problems + print the discussion.
"""

from problem1_lru_cache.lru_cache import LRUCache
from problem2_event_scheduler.event_scheduler import (
    can_attend_all,
    min_rooms_required,
    assign_rooms,
)
from discussion_analysis import DISCUSSION


def demo_lru_cache():
    print("=" * 60)
    print("PROBLEM 1 — LRU Cache Demo")
    print("=" * 60)

    cache = LRUCache(3)
    cache.put(1, 10)
    cache.put(2, 20)
    cache.put(3, 30)
    print(f"get(1) = {cache.get(1)}")   # 10
    print(f"get(2) = {cache.get(2)}")   # 20

    # Access key 1 again → key 3 becomes LRU
    cache.put(4, 40)                    # evicts key 3
    print(f"get(3) = {cache.get(3)}")   # -1 (evicted)
    print(f"get(4) = {cache.get(4)}")   # 40

    # Update existing key
    cache.put(1, 99)
    print(f"get(1) after update = {cache.get(1)}")  # 99
    print()


def demo_event_scheduler():
    print("=" * 60)
    print("PROBLEM 2 — Event Scheduler Demo")
    print("=" * 60)

    tests = [
        [(9, 10), (10, 11), (11, 12)],  # sequential
        [(9, 11), (10, 12)],            # overlap → False
        [(0, 30), (5, 10), (15, 20)],   # 2 rooms needed
        [(9, 10), (9, 10), (9, 10)],    # 3 rooms needed
    ]

    for events in tests:
        print(f"Events        : {events}")
        print(f"can_attend_all: {can_attend_all(events)}")
        print(f"min_rooms     : {min_rooms_required(events)}")
        print(f"room_assign   : {assign_rooms(events)}")
        print()


if __name__ == "__main__":
    demo_lru_cache()
    demo_event_scheduler()
    print(DISCUSSION)