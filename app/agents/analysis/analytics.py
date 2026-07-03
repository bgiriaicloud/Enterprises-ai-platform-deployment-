import logging
import numpy as np
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

def calculate_statistical_aggregations(data: List[float]) -> Dict[str, Any]:
    """Execute analytical calculations (mean, standard deviation, percentile)."""
    logger.info("Analysis calculations tool computing metrics...")
    if not data:
        return {"error": "Empty dataset input."}
    arr = np.array(data)
    return {
        "mean": float(np.mean(arr)),
        "std": float(np.std(arr)),
        "median": float(np.median(arr))
    }
