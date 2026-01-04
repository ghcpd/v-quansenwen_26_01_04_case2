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

    # Wait deterministically for completion instead of sleeping. The
    # wait_until_done API uses a threading.Event and avoids timing races.
    finished = processor.wait_until_done(timeout=0.5)
    assert finished, "background worker did not finish within timeout"
    assert processor.result == "Processed: test_item"
