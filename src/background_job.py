import threading
import time
import random

class DataProcessor:
    """
    Process data in a background thread to avoid blocking the main execution.
    """
    def __init__(self):
        self.result = None
        self._processing = False
        self._done_event = threading.Event()

    def process_data(self, data):
        """
        Starts processing data in a background thread.
        """
        self._processing = True
        self._done_event.clear()
        thread = threading.Thread(target=self._worker, args=(data,))
        thread.start()

    def _worker(self, data):
        """
        Simulates a workload that takes a variable amount of time.
        """
        # Simulate processing time between 50ms and 150ms
        # This variability is the root cause of the flakiness in tests
        # that assume a fixed upper bound for execution time.
        processing_time = random.uniform(0.05, 0.15)
        time.sleep(processing_time)
        
        self.result = f"Processed: {data}"
        self._processing = False
        self._done_event.set()

    def wait_for_completion(self):
        """
        Wait for the background processing to complete.
        """
        self._done_event.wait()
