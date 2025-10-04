class ListNode:
    def __init__(self, key):
        self.key = key
        self.next = None

class SortedLinkedListPQ:
    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size

    def insert(self, key):
        new_node = ListNode(key)
        if self.head is None or key < self.head.key:
            new_node.next = self.head
            self.head = new_node
            self._size += 1
            return
        prev = None
        curr = self.head
        while curr and curr.key <= key:
            prev = curr
            curr = curr.next
        prev.next = new_node
        new_node.next = curr
        self._size += 1

    def extract_min(self):
        if self.is_empty():
            raise IndexError("Lista vuota")
        min_key = self.head.key
        self.head = self.head.next
        self._size -= 1
        return min_key