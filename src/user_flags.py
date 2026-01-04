import time
import random
import threading

class FlagManager:
    """
    Manages feature flags with an in-memory cache for performance.

    Fixes for flakiness:
    - Make updates immediately visible by updating/invalidation the cache on write.
    - Add a lock to make concurrent access deterministic and safe.
    """
    def __init__(self):
        self._flags = {}
        self._cache = {}
        # Short TTL (Time To Live) for cache to balance freshness and performance
        self._cache_ttl = 0.02  # 20ms
        self._lock = threading.Lock()

    def set_flag(self, name, value):
        """
        Updates a feature flag.

        The 'persistence' latency is still simulated to mirror real-world timing,
        but we make the write atomic and immediately update the cache so callers
        see a consistent view.
        """
        # Simulate some latency in the persistence layer (e.g., database write)
        # Latency varies between 1ms and 50ms
        write_latency = random.uniform(0.001, 0.05)
        time.sleep(write_latency)

        now = time.time()
        with self._lock:
            self._flags[name] = value
            # Eagerly update the cache so subsequent get_flag() calls are consistent
            self._cache[name] = (value, now)

    def get_flag(self, name):
        """
        Retrieves a feature flag, using cache if available and fresh.
        """
        now = time.time()
        with self._lock:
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
