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
        Updates a feature flag.
        """
        # Simulate some latency in the persistence layer (e.g., database write)
        # Latency varies between 1ms and 50ms
        write_latency = random.uniform(0.001, 0.05)
        time.sleep(write_latency)
        
        self._flags[name] = value
        # NOTE: We intentionally 'forgot' to invalidate the cache here.
        # We are relying on the TTL to expire the old value.
        # This creates a race condition between the test execution speed and the TTL.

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
