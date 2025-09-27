# QRTracker Enhanced Railway System - Core API Main
# Smart India Hackathon 2025 - Indian Railways Track Fittings Management

from fastapi import FastAPI, HTTPException, Depends, BackgroundTasks, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import uvicorn
import logging
import time
from typing import Dict, Any

from app.config import settings
from app.database import init_db, get_db_connection
from app.api.routes import (
    components, qr_codes, analytics, maintenance, 
    inspection, vendor, udm_integration, auth, health
)

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager"""
    # Startup
    logger.info("🚄 Starting QRTracker Enhanced Railway System...")
    logger.info(f"Environment: {settings.ENVIRONMENT}")
    logger.info(f"Version: {settings.VERSION}")
    logger.info(f"Railway Zones: {len(settings.RAILWAY_ZONES)}")

    # Initialize database
    await init_db()
    logger.info("✅ Database initialized")

    # Startup health check
    try:
        db = await get_db_connection()
        logger.info("✅ Database connection verified")
    except Exception as e:
        logger.error(f"❌ Database connection failed: {e}")
        raise

    yield

    # Shutdown
    logger.info("🛑 Shutting down QRTracker Enhanced Railway System")

# Create FastAPI app
app = FastAPI(
    title="QRTracker Enhanced Railway Management System",
    description="""
    Smart India Hackathon 2025 - Indian Railways Track Fittings Management

    A comprehensive system for managing 26+ crore railway track fittings with:
    - UDM/TMS Portal Integration
    - AI-Powered Predictive Maintenance
    - Advanced QR Code Technology
    - Real-time Analytics & Monitoring

    Managing components across 17 Railway Zones:
    CR, ER, ECR, ECoR, NR, NCR, NFR, NWR, SR, SCR, SER, SECR, SWR, WR, WCR, NER, SCoR
    """,
    version=settings.VERSION,
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
    contact={
        "name": "Indian Railways - QRTracker Team",
        "email": "qrtracker@railway.gov.in",
        "url": "https://www.indianrailways.gov.in"
    },
    license_info={
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT"
    }
)

# Middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"],
    allow_headers=["*"],
)

app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["*"] if settings.ENVIRONMENT == "development" else settings.ALLOWED_HOSTS
)

# Request timing middleware
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)

    # Log slow requests
    if process_time > 1.0:
        logger.warning(f"Slow request: {request.method} {request.url} took {process_time:.2f}s")

    return response

# Exception handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    logger.error(f"HTTP {exc.status_code}: {exc.detail} for {request.method} {request.url}")
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "status": "error",
            "message": exc.detail,
            "timestamp": time.time(),
            "path": str(request.url)
        }
    )

@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {exc} for {request.method} {request.url}")
    return JSONResponse(
        status_code=500,
        content={
            "status": "error", 
            "message": "Internal server error",
            "timestamp": time.time(),
            "path": str(request.url)
        }
    )

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include API routes
app.include_router(health.router, prefix="/health", tags=["Health"])
app.include_router(auth.router, prefix="/api/v2/auth", tags=["Authentication"])
app.include_router(components.router, prefix="/api/v2/components", tags=["Components"])
app.include_router(qr_codes.router, prefix="/api/v2/qr", tags=["QR Codes"])
app.include_router(analytics.router, prefix="/api/v2/analytics", tags=["Analytics"])
app.include_router(maintenance.router, prefix="/api/v2/maintenance", tags=["Maintenance"])
app.include_router(inspection.router, prefix="/api/v2/inspection", tags=["Inspection"])
app.include_router(vendor.router, prefix="/api/v2/vendor", tags=["Vendor Management"])
app.include_router(udm_integration.router, prefix="/api/v2/udm", tags=["UDM Integration"])

# Root endpoint
@app.get("/")
async def root():
    """Root endpoint with system information"""
    return {
        "system": "QRTracker Enhanced Railway Management System",
        "version": settings.VERSION,
        "description": "Smart India Hackathon 2025 - Indian Railways Track Fittings Management",
        "organization": "Indian Railways",
        "api_docs": "/docs",
        "health_check": "/health",
        "railway_zones": settings.RAILWAY_ZONES,
        "component_types": ["elasticclip", "liner", "railpad", "sleeper"],
        "annual_components": {
            "elastic_clips": "10 crore",
            "liners": "5 crore", 
            "rail_pads": "8.5 crore",
            "sleepers": "30 lakh"
        },
        "integrations": ["UDM Portal", "TMS Portal", "IREPS"],
        "features": [
            "26+ Crore Component Tracking",
            "AI-Powered Predictive Maintenance", 
            "Laser QR Marking Technology",
            "Real-time Analytics",
            "Multi-Zone Management"
        ]
    }

# System information endpoint
@app.get("/api/v2/system/info")
async def system_info():
    """Detailed system information"""
    return {
        "system": {
            "name": "QRTracker Enhanced Railway Management System",
            "version": settings.VERSION,
            "environment": settings.ENVIRONMENT,
            "description": "Comprehensive railway track fittings management for Indian Railways"
        },
        "railway": {
            "zones": settings.RAILWAY_ZONES,
            "total_zones": len(settings.RAILWAY_ZONES),
            "component_types": ["elasticclip", "liner", "railpad", "sleeper"],
            "annual_procurement": {
                "elastic_clips": 100000000,  # 10 crore
                "liners": 50000000,          # 5 crore
                "rail_pads": 85000000,       # 8.5 crore
                "sleepers": 3000000          # 30 lakh
            }
        },
        "capabilities": {
            "qr_generation": True,
            "laser_marking": True,
            "predictive_maintenance": True,
            "real_time_analytics": True,
            "udm_integration": True,
            "tms_integration": True,
            "offline_support": True,
            "multi_language": True
        },
        "technical": {
            "database": "PostgreSQL + MongoDB + Redis",
            "ai_ml": "TensorFlow/PyTorch",
            "architecture": "Microservices",
            "deployment": "Kubernetes",
            "monitoring": "Prometheus/Grafana"
        }
    }

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.ENVIRONMENT == "development",
        workers=1 if settings.ENVIRONMENT == "development" else settings.WORKERS,
        log_level=settings.LOG_LEVEL.lower()
    )
