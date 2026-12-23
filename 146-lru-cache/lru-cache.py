class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.stack = deque()
    def get(self, key: int) -> int:
        if key in self.stack:
            self.stack.remove(key)
            self.stack.append(key)
        return self.cache[key] if key in self.cache.keys() else -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.stack.remove(key)
        self.cache[key] = value
        self.stack.append(key)
        if len(self.cache) > self.capacity:
            lru = self.stack.popleft()
            del self.cache[lru]
        

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)