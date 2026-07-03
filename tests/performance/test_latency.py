import pytest
import time
from app.utils.config import settings

def test_settings_lookup_performance():
    """Verify that settings lookups have negligible latency overhead."""
    start = time.perf_counter()
    for _ in range(1000):
        _ = settings.APP_NAME
    duration = time.perf_counter() - start
    
    # 1000 lookups should easily finish in less than 50 milliseconds
    assert duration < 0.05
