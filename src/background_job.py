import threading
import time
import random
from typing import Optional

class DataProcessor:
    """
    Process data in a background thread to avoid blocking the main execution.
    Provides a deterministic way for tests / callers to wait for completion
    using wait_for_completion().
    """
    def __init__(self):
        self.result = None
        self._processing = False
        self._lock = threading.Lock()
        self._done_event = threading.Event()
        self._thread: Optional[threading.Thread] = None

    def process_data(self, data):
        """
        Starts processing data in a background thread.
        """
        with self._lock:
            self._processing = True
            self._done_event.clear()
            self._thread = threading.Thread(target=self._worker, args=(data,), daemon=True)
            self._thread.start()

    def wait_for_completion(self, timeout: Optional[float] = None) -> bool:
        """
        Waits for the background processing to complete. Returns True if finished,
        False if the timeout was reached.
        """
        return self._done_event.wait(timeout)

    def _worker(self, data):
        """
        Simulates a workload that takes a variable amount of time.
        """
        # Simulate processing time between 50ms and 150ms
        processing_time = random.uniform(0.05, 0.15)
        time.sleep(processing_time)

        with self._lock:
            self.result = f"Processed: {data}"
            self._processing = False
            self._done_event.set()
