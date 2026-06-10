"""
Tests for Problem 2: Event Scheduler
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from problem2_event_scheduler.event_scheduler import (
    can_attend_all,
    min_rooms_required,
    assign_rooms,
)


# ── can_attend_all ───────────────────────────────────────────────────────── #

def test_can_attend_no_overlap():
    events = [(9, 10), (10, 11), (11, 12)]
    assert can_attend_all(events) is True
    print("PASS: test_can_attend_no_overlap")


def test_can_attend_with_overlap():
    events = [(9, 11), (10, 12)]
    assert can_attend_all(events) is False
    print("PASS: test_can_attend_with_overlap")


def test_can_attend_adjacent_not_overlap():
    """End == start should NOT count as overlap."""
    events = [(1, 2), (2, 3), (3, 4)]
    assert can_attend_all(events) is True
    print("PASS: test_can_attend_adjacent_not_overlap")


def test_can_attend_single_event():
    assert can_attend_all([(5, 10)]) is True
    print("PASS: test_can_attend_single_event")


def test_can_attend_empty():
    assert can_attend_all([]) is True
    print("PASS: test_can_attend_empty")


# ── min_rooms_required ───────────────────────────────────────────────────── #

def test_rooms_no_overlap():
    """Sequential events need only 1 room."""
    events = [(9, 10), (10, 11), (11, 12)]
    assert min_rooms_required(events) == 1
    print("PASS: test_rooms_no_overlap")


def test_rooms_all_overlap():
    """All events at the same time need as many rooms as events."""
    events = [(9, 10), (9, 10), (9, 10)]
    assert min_rooms_required(events) == 3
    print("PASS: test_rooms_all_overlap")


def test_rooms_partial_overlap():
    events = [(0, 30), (5, 10), (15, 20)]
    assert min_rooms_required(events) == 2
    print("PASS: test_rooms_partial_overlap")


def test_rooms_empty():
    assert min_rooms_required([]) == 0
    print("PASS: test_rooms_empty")


def test_rooms_single():
    assert min_rooms_required([(1, 5)]) == 1
    print("PASS: test_rooms_single")


# ── assign_rooms (bonus) ──────────────────────────────────────────────────── #

def test_assign_rooms_sequential():
    """Sequential events should all fit in Room A (1 unique room)."""
    events = [(1, 2), (2, 3), (3, 4)]
    result = assign_rooms(events)
    rooms_used = {r["room"] for r in result}
    assert len(rooms_used) == 1
    print("PASS: test_assign_rooms_sequential")


def test_assign_rooms_parallel():
    """3 overlapping events need 3 different rooms."""
    events = [(9, 10), (9, 10), (9, 10)]
    result = assign_rooms(events)
    rooms_used = {r["room"] for r in result}
    assert len(rooms_used) == 3
    print("PASS: test_assign_rooms_parallel")


def test_assign_rooms_mixed():
    """Check that room count matches min_rooms_required."""
    events = [(0, 30), (5, 10), (15, 20)]
    result = assign_rooms(events)
    rooms_used = {r["room"] for r in result}
    assert len(rooms_used) == min_rooms_required(events)
    print("PASS: test_assign_rooms_mixed")


if __name__ == "__main__":
    test_can_attend_no_overlap()
    test_can_attend_with_overlap()
    test_can_attend_adjacent_not_overlap()
    test_can_attend_single_event()
    test_can_attend_empty()

    test_rooms_no_overlap()
    test_rooms_all_overlap()
    test_rooms_partial_overlap()
    test_rooms_empty()
    test_rooms_single()

    test_assign_rooms_sequential()
    test_assign_rooms_parallel()
    test_assign_rooms_mixed()

    print("\nAll Event Scheduler tests passed!")