"""
FastAPI Application Example
Main entry point for the Student Management API
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from student_controller import router as student_router


# Create FastAPI application instance
app = FastAPI(
    title="Student Management API",
    description="API for managing student records with CRUD operations",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include student router
app.include_router(student_router)


# Root endpoint
@app.get("/", tags=["root"])
async def root():
    """
    Root endpoint with API information
    """
    return {
        "message": "Welcome to Student Management API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


# Health check endpoint
@app.get("/health", tags=["health"])
async def health_check():
    """
    Health check endpoint
    """
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main_example:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
