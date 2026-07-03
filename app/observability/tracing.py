import logging
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor, ConsoleSpanExporter
from app.utils.config import settings

logger = logging.getLogger(__name__)

def initialize_otel_tracer(service_name: str = "enterprise-ai-platform"):
    """Instantiate OpenTelemetry tracer provider hooks."""
    logger.info("Initializing OpenTelemetry tracer provider...")
    provider = TracerProvider()
    
    # Export spans to stdout console exporter by default
    processor = SimpleSpanProcessor(ConsoleSpanExporter())
    provider.add_span_processor(processor)
    
    trace.set_tracer_provider(provider)
    logger.info("OpenTelemetry tracer successfully established.")

tracer = trace.get_tracer("enterprise-ai-tracer")
