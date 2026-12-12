class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.freq = 1
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def add(self, node):
        node.next = self.tail
        node.prev = self.tail.prev
        self.tail.prev.next = node
        self.tail.prev = node
        self.size += 1

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        self.size -= 1

    def remove_lru(self):
        if self.size == 0:
            return None
        node = self.head.next
        self.remove(node)
        return node


class LFUCache:

    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
        self.freq_map = {}
        self.min_freq = 0

    def update(self, node):
        freq = node.freq
        self.freq_map[freq].remove(node)

        if self.freq_map[freq].size == 0:
            del self.freq_map[freq]

            if self.min_freq == freq:
                self.min_freq += 1

        node.freq += 1

        if node.freq not in self.freq_map:
            self.freq_map[node.freq] = DoublyLinkedList()

        self.freq_map[node.freq].add(node)

    def get(self, key):
        if key not in self.cache:
            return -1

        node = self.cache[key]
        self.update(node)

        return node.value

    def put(self, key, value):
        if self.capacity == 0:
            return

        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self.update(node)
            return
        if len(self.cache) >= self.capacity:
            lru = self.freq_map[self.min_freq].remove_lru()
            del self.cache[lru.key]
        node = Node(key, value)
        self.cache[key] = node
        if 1 not in self.freq_map:
            self.freq_map[1] = DoublyLinkedList()
        self.freq_map[1].add(node)
        self.min_freq = 1