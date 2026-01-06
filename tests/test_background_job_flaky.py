import pytest
from src.background_job import DataProcessor

def test_async_processing_completion():
    """
    Tests that the background job completes successfully using deterministic
    synchronization rather than fixed sleeps.
    """
    processor = DataProcessor()
    processor.process_data("test_item")

    # Wait for the job to finish deterministically
    finished = processor.wait_for_completion(timeout=0.5)
    assert finished, "Background job did not finish within timeout"
    assert processor.result == "Processed: test_item"
