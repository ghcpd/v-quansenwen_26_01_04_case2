import threading
import time
import random

class DataProcessor:
    """
    Process data in a background thread to avoid blocking the main execution.

    Fix: tests must not depend on arbitrary sleep durations. Add a
    synchronization primitive (threading.Event) and a wait_until_done
    helper so callers (and tests) can deterministically wait for
    completion instead of guessing timing.
    """
    def __init__(self):
        self.result = None
        self._processing = False
        # Event set when processing completes
        self._done_event = threading.Event()

    def process_data(self, data):
        """
        Starts processing data in a background thread.
        Returns immediately; use wait_until_done() to wait deterministically.
        """
        self._processing = True
        # Clear the event before starting work so waiters can block
        self._done_event.clear()
        thread = threading.Thread(target=self._worker, args=(data,))
        thread.daemon = True
        thread.start()

    def wait_until_done(self, timeout=None):
        """Block until the background worker finishes or timeout expires.

        Returns True if the worker finished, False if timed out.
        """
        return self._done_event.wait(timeout=timeout)

    def _worker(self, data):
        """
        Simulates a workload that takes a variable amount of time.
        """
        # Simulate processing time between 50ms and 150ms
        processing_time = random.uniform(0.05, 0.15)
        time.sleep(processing_time)
        
        self.result = f"Processed: {data}"
        self._processing = False
        # Signal completion to any waiters
        self._done_event.set()
