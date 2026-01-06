import time
import random

class FlagManager:
    """
    Manages feature flags with an in-memory cache for performance.
    """
    def __init__(self):
        self._flags = {}
        self._cache = {}
        # Short TTL (Time To Live) for cache to balance freshness and performance
        self._cache_ttl = 0.02  # 20ms

    def set_flag(self, name, value):
        """
        Updates a feature flag and immediately invalidates the cache.
        """
        # Simulate some latency in the persistence layer (e.g., database write)
        # Latency varies between 1ms and 50ms
        write_latency = random.uniform(0.001, 0.05)
        time.sleep(write_latency)
        
        self._flags[name] = value
        # FIXED: Immediately invalidate the cache for this flag after write
        # This ensures that the next get_flag call fetches the fresh value
        # instead of relying on the TTL which can race with variable write latency
        if name in self._cache:
            del self._cache[name]

    def get_flag(self, name):
        """
        Retrieves a feature flag, using cache if available and fresh.
        """
        now = time.time()
        
        # Check cache first
        if name in self._cache:
            val, timestamp = self._cache[name]
            # If cache is still valid (within TTL), return it
            if now - timestamp < self._cache_ttl:
                return val
        
        # Cache miss or expired: fetch from "source of truth"
        val = self._flags.get(name)
        
        # Update cache
        self._cache[name] = (val, now)
        return val
