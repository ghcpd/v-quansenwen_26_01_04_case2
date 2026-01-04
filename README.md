# Flaky Project Simulation

This project simulates a realistic software environment with intentional flaky tests.
It is designed to demonstrate common regression bugs related to timing, concurrency, and caching.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Fixes Applied

The flaky tests have been fixed by addressing the root causes of non-determinism:

### Background Job Flakiness (`test_background_job_flaky.py`)
- **Issue**: The test used a fixed `time.sleep(0.1)` to wait for background processing, but the processing time varied randomly between 0.05s and 0.15s, causing ~50% failure rate.
- **Fix**: Added proper synchronization using `threading.Event`. The `DataProcessor` now signals completion via an event, and the test waits for `wait_for_completion()` instead of sleeping.

### User Flags Flakiness (`test_user_flags_flaky.py`)
- **Issue**: The `FlagManager` cached flag values with a 20ms TTL but did not invalidate the cache on writes. Combined with random write latency (1ms-50ms), this created a race condition where reads could return stale cached values.
- **Fix**: Modified `set_flag()` to invalidate the cache entry immediately after updating the flag, ensuring subsequent reads fetch the fresh value.

After these changes, the tests pass 100% of the time across multiple runs.

## Running Tests

Run the test suite using pytest:

```bash
python -m pytest
```

To verify stability, run multiple times:

```bash
for i in {1..10}; do python -m pytest --tb=short; done
```

## Project Overview

The project consists of two main modules:

1.  `src/background_job.py`: A module for processing data in background threads.
2.  `src/user_flags.py`: A service for managing user feature flags with caching.

The flakiness stems from realistic engineering trade-offs and assumptions about timing and performance.
