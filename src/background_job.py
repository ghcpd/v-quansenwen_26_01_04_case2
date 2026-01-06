import threading
import time
import random

class DataProcessor:
    """
    Process data in a background thread to avoid blocking the main execution.

    Fixes for flakiness:
    - Use a threading.Event to signal completion so callers/tests can wait
      deterministically instead of relying on fixed sleeps.
    - Expose a non-blocking process_data() and a wait_for_completion() method
      so background behaviour is preserved but tests can be reliable.
    """
    def __init__(self):
        self.result = None
        self._processing = False
        self._done = threading.Event()
        self._thread = None

    def process_data(self, data):
        """
        Starts processing data in a background thread (non-blocking).

        Do NOT rely on time.sleep in callers/tests — use wait_for_completion().
        """
        # Prepare synchronization primitives for this run
        self._done.clear()
        self._processing = True

        thread = threading.Thread(target=self._worker, args=(data,), daemon=True)
        self._thread = thread
        thread.start()

    def wait_for_completion(self, timeout=None):
        """Block until the current background processing finishes or timeout.

        Returns True if processing finished before timeout, False otherwise.
        Tests should use this instead of time.sleep to avoid flakiness.
        """
        finished = self._done.wait(timeout)
        return bool(finished)

    def join(self, timeout=None):
        """Join the background thread if present (optional helper)."""
        if self._thread is not None:
            self._thread.join(timeout)

    @property
    def is_processing(self):
        return bool(self._processing)

    def _worker(self, data):
        """
        Simulates a workload that takes a variable amount of time.
        The variability is acceptable in production; tests must synchronize
        using wait_for_completion() rather than assuming fixed bounds.
        """
        # Simulate processing time between 50ms and 150ms
        processing_time = random.uniform(0.05, 0.15)
        time.sleep(processing_time)

        self.result = f"Processed: {data}"
        self._processing = False
        self._done.set()
