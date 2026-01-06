import pytest
from src.user_flags import FlagManager

def test_flag_update_consistency():
    """
    Tests that updating a flag is immediately reflected in subsequent reads.
    
    FIX EXPLANATION:
    The original code had a race condition: set_flag did not invalidate the cache,
    relying instead on a 20ms TTL. However, set_flag has variable latency (1-50ms).
    This caused the test to sometimes return stale cached values.
    
    The fix adds cache invalidation on write in set_flag(). Now when a flag is updated,
    the cache entry is deleted immediately, ensuring the next get_flag() fetches
    the fresh value from the flags dictionary. This is deterministic and doesn't
    depend on timing or TTL races.
    """
    manager = FlagManager()
    
    # 1. Initialize and cache the value
    manager.set_flag("dark_mode", False)
    assert manager.get_flag("dark_mode") is False
    
    # 2. Update the value
    # Cache is invalidated immediately in set_flag, regardless of write latency
    manager.set_flag("dark_mode", True)
    
    # 3. Verify update
    # get_flag will always see the fresh value now because the cache was invalidated
    assert manager.get_flag("dark_mode") is True
