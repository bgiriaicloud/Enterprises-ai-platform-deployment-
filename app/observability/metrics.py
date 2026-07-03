import logging
from prometheus_client import Counter, Histogram, Gauge

logger = logging.getLogger(__name__)

# Register standard Prometheus instrumentation metrics
request_counter = Counter(
    "platform_api_requests_total",
    "Total API requests processed by the platform.",
    ["method", "endpoint", "status"]
)

execution_latency_histogram = Histogram(
    "platform_agent_execution_seconds",
    "Total execution time taken by specialized agent operations.",
    ["agent_name"]
)

active_workflows_gauge = Gauge(
    "platform_active_workflows_count",
    "Active running workflows executing inside the graph state machine."
)

logger.info("Prometheus instrumentation metrics compiled successfully.")
