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

    # Non-blocking: processing should be in the background
    assert processor.is_processing is True

    # Wait deterministically for completion (avoid fixed sleeps in tests)
    assert processor.wait_for_completion(timeout=0.5) is True

    assert processor.result == "Processed: test_item"
