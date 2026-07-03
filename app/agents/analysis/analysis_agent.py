import logging
from typing import Dict, Any
from app.agents.base_agent import BaseAgent
from app.agents.analysis.dataframe import load_data_into_dataframe
from app.agents.analysis.analytics import calculate_statistical_aggregations
from app.agents.analysis.visualization import generate_analytics_chart

logger = logging.getLogger(__name__)

class AnalysisAgent(BaseAgent):
    """Analysis agent executing analytical lookups, aggregations, and plotting charts."""
    def __init__(self):
        super().__init__(
            name="Analysis",
            default_model="gemini-1.5-flash",
            system_prompt="You are the Analysis Agent. Review and structure quantitative analytics tables."
        )
        self.register_tool("load_dataframe", load_data_into_dataframe)
        self.register_tool("aggregations", calculate_statistical_aggregations)
        self.register_tool("plotting", generate_analytics_chart)

    async def run(self, task_description: str, context: Dict[str, Any]) -> Dict[str, Any]:
        logger.info(f"{self.name} processing: '{task_description}'")
        
        # Ingest and aggregate
        stats = calculate_statistical_aggregations([12.5, 45.8, 92.1, 10.4])
        # Generate chart visualization
        chart_result = generate_analytics_chart("Performance Metrics", ["lat", "cpu", "mem"], [12.5, 45.8, 92.1])
        
        return {
            "statistics": stats,
            "chart": chart_result
        }
