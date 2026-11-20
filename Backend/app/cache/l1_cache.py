from collections import OrderedDict
from threading import RLock


class L1Cache:
    def __init__(self, capacity=100):
        self.capacity = capacity
        self.cache = OrderedDict()
        self.hits = 0
        self.misses = 0
        self.lock = RLock()

    def normalize_query(self, query):
        return " ".join(query.lower().strip().split())

    def get(self, query):
        key = self.normalize_query(query)

        with self.lock:
            if key not in self.cache:
                self.misses += 1
                return None

            self.hits += 1
            self.cache.move_to_end(key)

            return self.cache[key]

    def put(self, query, value):
        key = self.normalize_query(query)

        with self.lock:
            if key in self.cache:
                self.cache.move_to_end(key)

            self.cache[key] = value

            if len(self.cache) > self.capacity:
                self.cache.popitem(last=False)

    def get_stats(self):
        with self.lock:
            total = self.hits + self.misses

            return {
                "hits": self.hits,
                "misses": self.misses,
                "hit_ratio": self.hits / total if total else 0,
                "size": len(self.cache),
                "capacity": self.capacity
            }

    def clear(self):
        with self.lock:
            self.cache.clear()
            self.hits = 0
            self.misses = 0