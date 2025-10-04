class ListNode:
    def __init__(self, key):
        self.key = key
        self.next = None

class UnsortedLinkedListPQ:
    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size

    def insert(self, key):
        new_node = ListNode(key)
        new_node.next = self.head
        self.head = new_node
        self._size += 1

    def extract_min(self):
        if self.is_empty():
            raise IndexError("Lista vuota")
        #cerca il minimo
        prev_min = None
        min_node = self.head
        prev = None
        curr = self.head
        while curr:
            if curr.key < min_node.key:
                min_node = curr
                prev_min = prev
            prev = curr
            curr = curr.next
        #rimuove il min_node
        if prev_min is None:  #il minimo era in testa
            self.head = min_node.next
        else:
            prev_min.next = min_node.next
        self._size -= 1
        return min_node.key