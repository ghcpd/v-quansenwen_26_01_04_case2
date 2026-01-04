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

## Observing Flakiness

The tests in this project are designed to be **flaky**. They will not pass 100% of the time, nor fail 100% of the time.

To observe the flaky behavior, run the tests multiple times:

```bash
# Run 10 times
for i in {1..10}; do python -m pytest; done
```

Or simply run `python -m pytest` repeatedly.

## Project Overview

The project consists of two main modules:

1.  `src/background_job.py`: A module for processing data in background threads.
2.  `src/user_flags.py`: A service for managing user feature flags with caching.

The flakiness stems from realistic engineering trade-offs and assumptions about timing and performance.
