import time
import uuid
import logging
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response

logger = logging.getLogger(__name__)

class AuthCorrelationMiddleware(BaseHTTPMiddleware):
    """Middleware executing correlation injection to track API requests across microservices."""
    async def dispatch(self, request: Request, call_next) -> Response:
        correlation_id = request.headers.get("X-Correlation-ID") or str(uuid.uuid4())
        request.state.correlation_id = correlation_id
        
        response: Response = await call_next(request)
        response.headers["X-Correlation-ID"] = correlation_id
        return response

class LoggingMiddleware(BaseHTTPMiddleware):
    """Middleware executing timing of requests, resource profiling and standardized logging."""
    async def dispatch(self, request: Request, call_next) -> Response:
        start_time = time.perf_counter()
        method = request.method
        path = request.url.path
        correlation_id = getattr(request.state, "correlation_id", "none")
        
        logger.info(f"Incoming: {method} {path} | TraceID: {correlation_id}")
        
        try:
            response = await call_next(request)
            duration = time.perf_counter() - start_time
            logger.info(
                f"Outgoing: {method} {path} | Status: {response.status_code} | "
                f"Latency: {duration:.4f}s | TraceID: {correlation_id}"
            )
            return response
        except Exception as e:
            duration = time.perf_counter() - start_time
            logger.error(
                f"Request Failure: {method} {path} | Error: {str(e)} | "
                f"Latency: {duration:.4f}s | TraceID: {correlation_id}"
            )
            raise e
