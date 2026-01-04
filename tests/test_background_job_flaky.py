import time
import pytest
from src.background_job import DataProcessor

def test_async_processing_completion():
    """
    Tests that the background job completes successfully.
    
    FLAKY BEHAVIOR:
    This test assumes the background job will finish within 0.1 seconds.
    However, the job is configured to take between 0.05s and 0.15s.
    Roughly 50% of the time, this test will fail because the job hasn't finished yet.
    """
    processor = DataProcessor()
    processor.process_data("test_item")
    
    # Wait for the job to finish
    # The developer assumed 0.1s is "plenty of time"
    time.sleep(0.1)
    
    assert processor.result == "Processed: test_item"
