import logging
import pandas as pd
from typing import Dict, Any

logger = logging.getLogger(__name__)

def load_data_into_dataframe(source_path: str) -> Dict[str, Any]:
    """Load analytical CSV files safely using pandas."""
    logger.info(f"Analysis tool reading dataset: '{source_path}'")
    # Simulate loading pandas DF
    df = pd.DataFrame({"metrics": ["latency", "cpu", "memory"], "values": [0.35, 78.4, 45.1]})
    return {"columns": list(df.columns), "row_count": len(df), "preview": df.to_dict(orient="records")}
