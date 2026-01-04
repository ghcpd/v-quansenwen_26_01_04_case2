import time
import pytest
from src.background_job import DataProcessor

def test_async_processing_completion():
    """
    Tests that the background job completes successfully.
    
    FIX EXPLANATION:
    Instead of using a fixed sleep(0.1) that could be flaky when processing takes
    0.05-0.15 seconds, we now use the wait_for_completion() method that blocks until
    the background job signals completion via threading.Event. This is deterministic
    and doesn't depend on timing assumptions.
    """
    processor = DataProcessor()
    processor.process_data("test_item")
    
    # Wait for the job to finish using a proper synchronization primitive
    # This is deterministic and works regardless of processing time variability
    completed = processor.wait_for_completion(timeout=5.0)
    
    assert completed, "Background job did not complete within timeout"
    assert processor.result == "Processed: test_item"
