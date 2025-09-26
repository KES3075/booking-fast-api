from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging
import time

from app.core.config import settings
from app.core.logging import setup_logging, get_logger
from app.api.api import api_router

# Setup logging
setup_logging()
logger = get_logger(__name__)

# Create FastAPI application
app = FastAPI(
    title=settings.project_name,
    version=settings.project_version,
    description="FastAPI application for Cal.com API integration with PostgreSQL",
    openapi_url=f"{settings.api_v1_prefix}/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this properly for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Log all requests"""
    start_time = time.time()
    
    response = await call_next(request)
    
    process_time = time.time() - start_time
    logger.info(
        "Request processed",
        method=request.method,
        url=str(request.url),
        status_code=response.status_code,
        process_time=round(process_time, 4)
    )
    
    return response


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """Handle HTTP exceptions"""
    logger.error(
        "HTTP exception occurred",
        status_code=exc.status_code,
        detail=exc.detail,
        url=str(request.url),
        method=request.method
    )
    
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "message": exc.detail,
                "status_code": exc.status_code
            }
        }
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Handle general exceptions"""
    logger.error(
        "Unexpected exception occurred",
        error=str(exc),
        url=str(request.url),
        method=request.method,
        exc_info=True
    )
    
    return JSONResponse(
        status_code=500,
        content={
            "error": {
                "message": "Internal server error",
                "status_code": 500
            }
        }
    )


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Cal.com FastAPI Integration - API v2",
        "version": settings.project_version,
        "api_version": "v2",
        "docs": "/docs",
        "api": settings.api_v1_prefix,
        "features": {
            "platform": "✅ Platform managed users (OAuth client credentials)",
            "organizations": "✅ Organization-wide user and team management",
            "slots": "✅ Advanced slot reservation system",
            "enhanced_bookings": "✅ Recording, transcripts, reassignment",
            "conferencing": "✅ Conferencing app management",
            "calendars": "✅ Calendar integration management",
            "full_crud": "✅ Complete CRUD operations for all resources",
            "webhooks": "✅ Enhanced webhook events",
            "teams": "✅ Advanced team and membership management"
        },
        "authentication": {
            "api_key": "Standard API key authentication",
            "oauth_client": "OAuth client credentials for platform customers",
            "managed_user": "Managed user access tokens"
        },
        "cal_com_docs": "https://cal.com/docs/api-reference/v2/introduction"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": time.time(),
        "environment": settings.environment,
        "cal_com_api": settings.calcom_api_base_url
    }


@app.get("/api-comparison")
async def api_comparison():
    """Compare Cal.com API v2 vs Calendly API capabilities"""
    return {
        "title": "Cal.com API v2 vs Calendly API Comparison",
        "cal_com_v2_advantages": {
            "platform_managed_users": "✅ Create and manage users via platform API",
            "slot_reservations": "✅ Advanced slot reservation system",
            "enhanced_bookings": "✅ Recordings, transcripts, reassignment",
            "organization_management": "✅ Organization-wide user and team management",
            "conferencing_integration": "✅ Connect and manage conferencing apps",
            "calendar_management": "✅ Calendar connection management",
            "three_auth_methods": "✅ API key, OAuth client, managed user tokens",
            "create_event_types": "✅ Can create event types via API",
            "full_crud": "✅ Complete CRUD operations on all resources",
            "teams": "✅ Advanced team management capabilities",
            "open_source": "✅ Open source platform"
        },
        "calendly_limitations": {
            "no_platform_api": "❌ No managed user functionality",
            "no_slot_reservations": "❌ No slot reservation system",
            "basic_bookings": "❌ Limited booking management",
            "create_event_types": "❌ Cannot create event types via API",
            "limited_crud": "❌ Mostly read-only operations",
            "single_auth": "❌ Only API key authentication",
            "proprietary": "❌ Closed source platform"
        },
        "cal_com_v2_endpoints": {
            "platform": "Managed users, OAuth, token management",
            "organizations": "Organization-wide user/team management",
            "slots": "Advanced slot reservation system",
            "bookings": "Enhanced booking lifecycle (recordings, transcripts)",
            "conferencing": "App connection and management",
            "calendars": "Calendar integration management",
            "users": "Full CRUD operations",
            "event_types": "Full CRUD operations", 
            "schedules": "Full CRUD operations",
            "teams": "Advanced team management",
            "webhooks": "Enhanced webhook events"
        },
        "authentication_comparison": {
            "cal_com_v2": {
                "api_key": "Standard user API key",
                "oauth_client": "Platform OAuth credentials",
                "managed_user": "Individual user access tokens"
            },
            "calendly": {
                "api_key": "Only personal access tokens"
            }
        },
        "use_case_comparison": {
            "saas_platforms": {
                "cal_com": "✅ Full platform API with managed users",
                "calendly": "❌ No managed user functionality"
            },
            "enterprise": {
                "cal_com": "✅ Organization management + teams",
                "calendly": "❌ Limited enterprise features"
            },
            "white_label": {
                "cal_com": "✅ Complete white-label solution",
                "calendly": "❌ Limited customization"
            }
        },
        "documentation": {
            "cal_com_v2": "https://cal.com/docs/api-reference/v2/introduction",
            "calendly": "https://developer.calendly.com/api-docs"
        }
    }


# Include API router
app.include_router(api_router, prefix=settings.api_v1_prefix)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8001,  # Different port from Calendly app
        reload=settings.debug,
        log_level=settings.log_level.lower()
    )
