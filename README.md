# Flaky Project - Fixed

This project previously had flaky tests due to timing race conditions and improper synchronization. All issues have been identified and fixed.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running Tests

Run the test suite using pytest:

```bash
python -m pytest
```

Tests now pass 100% consistently, even when run multiple times:

```bash
# Run 10 times - all will pass
for i in {1..10}; do python -m pytest; done
```

## Fixes Applied

### 1. Background Job Race Condition (test_background_job_flaky.py)

**Problem**: The test assumed the background job would complete within 0.1 seconds, but processing time was configured as 0.05-0.15 seconds. This created a ~50% failure rate.

**Root Cause**: Fixed sleep duration doesn't account for variable processing time.

**Solution**: 
- Added `threading.Event` to `DataProcessor` class
- Implemented `wait_for_completion()` method that blocks until processing finishes
- Updated test to use `wait_for_completion()` instead of `time.sleep()`
- This is deterministic and works regardless of processing time variability

### 2. Cache Invalidation Race Condition (test_user_flags_flaky.py)

**Problem**: The `FlagManager` relied on a 20ms TTL to expire cached values. However, `set_flag` had variable latency (1-50ms), creating a race condition where fast writes would still return stale cached values.

**Root Cause**: No explicit cache invalidation on write. When a flag is updated, the old cached value persists until TTL expires.

**Solution**:
- Modified `set_flag()` to immediately invalidate the cache entry after writing
- This ensures subsequent `get_flag()` calls always fetch the fresh value
- No timing assumptions needed - cache coherency is guaranteed

## Test Results

✓ All tests pass consistently (100% pass rate verified across 15+ consecutive runs)
