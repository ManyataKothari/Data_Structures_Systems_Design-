"""
Tests for Problem 1: LRU Cache
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from problem1_lru_cache.lru_cache import LRUCache


def test_basic_get_put():
    cache = LRUCache(2)
    cache.put(1, 10)
    cache.put(2, 20)
    assert cache.get(1) == 10, "Should return 10 for key 1"
    assert cache.get(2) == 20, "Should return 20 for key 2"
    print("PASS: test_basic_get_put")


def test_eviction():
    """When capacity is full, the least recently used item is evicted."""
    cache = LRUCache(2)
    cache.put(1, 10)
    cache.put(2, 20)
    cache.put(3, 30)  # capacity full → key 1 should be evicted
    assert cache.get(1) == -1, "Key 1 should have been evicted"
    assert cache.get(2) == 20
    assert cache.get(3) == 30
    print("PASS: test_eviction")


def test_get_updates_recency():
    """Accessing a key should protect it from eviction."""
    cache = LRUCache(2)
    cache.put(1, 10)
    cache.put(2, 20)
    cache.get(1)       # key 1 is now most recently used
    cache.put(3, 30)   # key 2 (LRU) should be evicted, not key 1
    assert cache.get(1) == 10, "Key 1 should still be present"
    assert cache.get(2) == -1, "Key 2 should have been evicted"
    assert cache.get(3) == 30
    print("PASS: test_get_updates_recency")


def test_update_existing_key():
    """Putting an existing key should update its value, not add a new entry."""
    cache = LRUCache(2)
    cache.put(1, 10)
    cache.put(1, 99)   # update
    assert cache.get(1) == 99, "Value should be updated to 99"
    print("PASS: test_update_existing_key")


def test_missing_key():
    cache = LRUCache(2)
    assert cache.get(99) == -1, "Missing key should return -1"
    print("PASS: test_missing_key")


def test_capacity_one():
    """Edge case: cache of size 1."""
    cache = LRUCache(1)
    cache.put(1, 10)
    cache.put(2, 20)   # evicts key 1
    assert cache.get(1) == -1
    assert cache.get(2) == 20
    print("PASS: test_capacity_one")


if __name__ == "__main__":
    test_basic_get_put()
    test_eviction()
    test_get_updates_recency()
    test_update_existing_key()
    test_missing_key()
    test_capacity_one()
    print("\nAll LRU Cache tests passed!")