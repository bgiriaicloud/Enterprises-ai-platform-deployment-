import logging
from fastapi import Request
from fastapi.responses import JSONFormatter, JSONResponse

logger = logging.getLogger(__name__)

class PlatformException(Exception):
    """Abstract baseline class for all customized platform-level execution exceptions."""
    def __init__(self, message: str, code: int = 500):
        super().__init__(message)
        self.message = message
        self.code = code

class DatabaseConnectionException(PlatformException):
    def __init__(self, message: str):
        super().__init__(message, code=503)

class AgentExecutionException(PlatformException):
    def __init__(self, message: str):
        super().__init__(message, code=422)

class SecurityValidationException(PlatformException):
    def __init__(self, message: str):
        super().__init__(message, code=403)

async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Consolidates application-level exceptions, returning standardized schema JSON responses."""
    code = 500
    message = "Internal application error encountered."
    
    if isinstance(exc, PlatformException):
        code = exc.code
        message = exc.message
    else:
        logger.error(f"Unhandled critical exception trace: {exc}", exc_info=True)
        
    return JSONResponse(
        status_code=code,
        content={
            "status": "error",
            "code": code,
            "message": message,
            "path": request.url.path
        }
    )
