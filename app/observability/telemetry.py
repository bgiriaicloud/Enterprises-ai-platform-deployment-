import logging
from app.observability.logging import configure_structured_logging
from app.observability.tracing import initialize_otel_tracer

logger = logging.getLogger(__name__)

def configure_platform_telemetry():
    """Initializes centralized observability pipelines (logs, traces)."""
    configure_structured_logging(level="INFO")
    initialize_otel_tracer()
    logger.info("Centralized platform telemetry activated successfully.")
