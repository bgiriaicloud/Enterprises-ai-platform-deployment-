from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router as api_router
from app.api.middleware import LoggingMiddleware, AuthCorrelationMiddleware
from app.lifespan import lifespan
from app.utils.exceptions import global_exception_handler, PlatformException
from app.utils.config import settings

def create_app() -> FastAPI:
    """FastAPI Application factory configuring global middlewars, routes and exceptions."""
    app = FastAPI(
        title=settings.APP_NAME,
        version="0.1.0",
        description="Enterprise multi-agentic orchestration platform.",
        lifespan=lifespan,
    )

    # CORS configuration
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Custom Middlewares
    app.add_middleware(AuthCorrelationMiddleware)
    app.add_middleware(LoggingMiddleware)

    # Router attachment
    app.include_router(api_router, prefix="/api/v1")

    # Global Exception Handlers
    app.add_exception_handler(PlatformException, global_exception_handler)
    app.add_exception_handler(Exception, global_exception_handler)

    return app

app = create_app()
