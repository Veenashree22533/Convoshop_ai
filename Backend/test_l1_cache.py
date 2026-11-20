from app.cache.l1_cache import L1Cache

cache = L1Cache(capacity=2)

# First query: cache miss
print("First:", cache.get("Best phone under 20000"))

# Store an answer
cache.put("Best phone under 20000", "Recommended phone A")

# Same query: cache hit
print("Second:", cache.get("Best phone under 20000"))

# Normalization test: extra spaces and capital letters
print("Third:", cache.get("  BEST PHONE UNDER 20000  "))

# Add more queries to test LRU eviction
cache.put("Best laptop under 50000", "Laptop A")
cache.get("Best phone under 20000")
cache.put("Best smartwatch under 10000", "Watch A")

# Phone query should still exist; laptop should be evicted
print("Phone:", cache.get("Best phone under 20000"))
print("Laptop:", cache.get("Best laptop under 50000"))

print("Stats:", cache.get_stats())