import pytest
from src.user_flags import FlagManager

def test_flag_update_consistency():
    """
    Tests that updating a flag is immediately reflected in subsequent reads.
    
    FLAKY BEHAVIOR:
    The FlagManager uses a 20ms TTL cache and does not invalidate on write.
    The set_flag method has a simulated latency of 1ms to 50ms.
    
    Scenario A (Fail):
    1. set_flag takes 5ms (fast write).
    2. get_flag is called immediately.
    3. Time elapsed since previous get_flag (if any) or just the race:
       - Initial get_flag caches 'False' at T0.
       - set_flag starts at T0 + epsilon.
       - set_flag finishes at T0 + 5ms.
       - Second get_flag called at T0 + 6ms.
       - Cache check: (T0 + 6ms) - T0 = 6ms < 20ms TTL.
       - Returns cached 'False'. ASSERTION FAILS.
       
    Scenario B (Pass):
    1. set_flag takes 40ms (slow write).
    2. get_flag is called at T0 + 41ms.
    3. Cache check: (T0 + 41ms) - T0 = 41ms > 20ms TTL.
    4. Cache expired. Fetches 'True'. ASSERTION PASSES.
    """
    manager = FlagManager()
    
    # 1. Initialize and cache the value
    manager.set_flag("dark_mode", False)
    assert manager.get_flag("dark_mode") is False
    
    # 2. Update the value
    # This operation takes random time (1ms - 50ms)
    manager.set_flag("dark_mode", True)
    
    # 3. Verify update
    # If step 2 was fast, we might hit the stale cache from step 1
    assert manager.get_flag("dark_mode") is True
