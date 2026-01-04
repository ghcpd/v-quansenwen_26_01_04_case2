# Flaky Project Simulation

This project simulates a realistic software environment with intentional flaky tests.
It is designed to demonstrate common regression bugs related to timing, concurrency, and caching.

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

## Observing Flakiness (historical)

The tests in this project were originally designed to be **flaky** (timing and cache races).

## Stability fixes (2026-01-04)

Flakiness has been fixed so the test-suite is now deterministic:

- DataProcessor: added wait_for_completion(timeout) and is_processing so callers/tests can synchronize on completion instead of using fixed sleeps.
- FlagManager: made cache updates atomic on write and added a lock; get_flag() now returns the most-recent value immediately after set_flag().

Run the (now-stable) test suite:

```bash
# run once
python -m pytest -q

# run repeatedly to confirm stability
for i in {1..10}; do python -m pytest -q || break; done
```

## Project Overview

The project consists of two main modules:

1.  `src/background_job.py`: A module for processing data in background threads.
2.  `src/user_flags.py`: A service for managing user feature flags with caching.

The flakiness stems from realistic engineering trade-offs and assumptions about timing and performance.
