import time
import pytest
from src.background_job import DataProcessor

def test_async_processing_completion():
    """
    Tests that the background job completes successfully.
    
    FLAKY BEHAVIOR FIXED:
    Instead of relying on a fixed sleep time, we now use proper synchronization
    with threading.Event to wait for the background job to complete.
    """
    processor = DataProcessor()
    processor.process_data("test_item")
    
    # Wait for the job to finish using proper synchronization
    processor.wait_for_completion()
    
    assert processor.result == "Processed: test_item"
