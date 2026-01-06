import time
import random

class FlagManager:
    """
    Manages feature flags with an in-memory cache for performance.

    Fix: invalidate or update the cache immediately on writes so callers
    see the updated value deterministically. Tests should not rely on
    timing-based TTL expirations.
    """
    def __init__(self):
        self._flags = {}
        self._cache = {}
        # Short TTL (Time To Live) for cache to balance freshness and performance
        self._cache_ttl = 0.02  # 20ms

    def set_flag(self, name, value):
        """
        Updates a feature flag.

        Side-effect: update the in-memory cache immediately so subsequent
        get_flag calls return the new value deterministically.
        """
        # Simulate some latency in the persistence layer (e.g., database write)
        # Latency varies between 1ms and 50ms (kept for realism but tests won't
        # rely on timing to observe changes).
        write_latency = random.uniform(0.001, 0.05)
        time.sleep(write_latency)
        
        self._flags[name] = value
        # Immediately update the cache so readers observe the new value.
        self._cache[name] = (value, time.time())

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
