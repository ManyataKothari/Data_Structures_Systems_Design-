"""
Problem 1: LRU Cache Implementation

WHY THESE DATA STRUCTURES?
---------------------------
We use TWO structures together:

1. HashMap (dict):
   - Lets us find any key instantly -> O(1) lookup
   - Without it, we'd scan the whole list every time = O(n). Too slow.

2. Doubly Linked List:
   - Lets us move a node to "most recently used" position instantly -> O(1)
   - The HEAD side = most recently used
   - The TAIL side = least recently used (first to get evicted)
   - "Doubly" means each node knows both its prev AND next neighbour,
     so we can remove/insert any node in O(1) without scanning.

Together: HashMap gives us the node instantly,
LinkedList gives us O(1) re-ordering.
That is why this combo is the classic LRU solution.
"""


class Node:
    """A single node in our doubly linked list. Stores key + value."""
    def __init__(self, key=0, value=0):
        self.key = key
        self.value = value
        self.prev = None  # pointer to previous node
        self.next = None  # pointer to next node


class LRUCache:
    """
    LRU Cache with O(1) get and put.

    Internal layout of the linked list:
        HEAD <-> most_recent <-> ... <-> least_recent <-> TAIL

    HEAD and TAIL are dummy sentinel nodes -- they never hold real data.
    They just make insert/remove logic cleaner (no null-check edge cases).
    """

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}  # key -> Node (for O(1) lookup)

        # Dummy sentinel nodes (boundaries of the list)
        self.head = Node()  # left boundary  (most-recently-used side)
        self.tail = Node()  # right boundary (least-recently-used side)

        self.head.next = self.tail
        self.tail.prev = self.head

    # ------------------------------------------------------------------
    #  Internal helpers
    # ------------------------------------------------------------------

    def _remove(self, node):
        """
        Unlink a node from wherever it currently sits in the list.
        O(1) -- we just rewire two pointers.
        """
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node

    def _insert_at_front(self, node):
        """
        Place a node right after HEAD (marks it most-recently-used).
        O(1) -- we just rewire two pointers.
        """
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    # ------------------------------------------------------------------
    #  Public API
    # ------------------------------------------------------------------

    def get(self, key):
        """
        Return the value for key, or -1 if not present.
        Also promotes the accessed node to most-recently-used.
        Time: O(1)
        """
        if key not in self.cache:
            return -1

        node = self.cache[key]
        self._remove(node)           # pull out of current spot
        self._insert_at_front(node)  # put at the front (most recent)
        return node.value

    def put(self, key, value):
        """
        Insert or update a key-value pair.
        If at capacity, evict the least-recently-used item first.
        Time: O(1)
        """
        if key in self.cache:
            # Key exists -> update value and move to front
            node = self.cache[key]
            node.value = value
            self._remove(node)
            self._insert_at_front(node)
            return

        if len(self.cache) >= self.capacity:
            # Evict LRU: it is always the node just before TAIL
            lru_node = self.tail.prev
            self._remove(lru_node)
            del self.cache[lru_node.key]

        # Add the new node at the front
        new_node = Node(key, value)
        self.cache[key] = new_node
        self._insert_at_front(new_node)


# ------------------------------------------------------------------
# Quick demo
# ------------------------------------------------------------------
if __name__ == "__main__":
    cache = LRUCache(3)
    cache.put(1, 10)
    cache.put(2, 20)
    cache.put(3, 30)
    print(cache.get(1))    # 10
    print(cache.get(2))    # 20
    cache.put(4, 40)       # evicts key 3 (LRU)
    print(cache.get(3))    # -1  (evicted)
    print(cache.get(4))    # 40
    cache.put(1, 99)       # update existing key
    print(cache.get(1))    # 99