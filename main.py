from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, HttpUrl
import logging

# Import the logic we wrote in scraper.py
from scraper import analyze_url

# Initialize the application
app = FastAPI(
    title="Page Pulse API",
    description="URL Auditing Tool for Digital Heroes Internship Task",
    version="1.0.0"
)

# Set up basic logging for future debugging if deployed
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Define strict input schema
class AuditRequest(BaseModel):
    url: str

# Define strict output schema matching scraper.py
# Define strict output schema matching scraper.py
class AuditResponse(BaseModel):
    url: str
    status_code: int
    response_time_ms: float
    title: str
    meta_description: str
    h1_count: int
    images_missing_alt: int
    total_images: int
    word_count: int
    health_score: int         # NEW: Added Health Score
    recommendations: list[str] # NEW: Added Recommendations

# Mount the static directory to serve CSS and JS assets
app.mount("/static", StaticFiles(directory="static"), name="static")

# Route for the frontend UI
@app.get("/")
async def serve_ui():
    return FileResponse("static/index.html")

# API Endpoint for the URL auditing tool
@app.post("/api/audit", response_model=AuditResponse)
async def audit_endpoint(request: AuditRequest):
    logger.info(f"Received audit request for: {request.url}")
    try:
        # Call the scraper logic
        report = analyze_url(request.url)
        return report
    except ValueError as ve:
        # Catch our custom validations (timeouts, non-HTML) and return a 400 Bad Request
        logger.warning(f"Validation error for {request.url}: {str(ve)}")
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        # Catch completely unexpected crashes to prevent server failure
        logger.error(f"Unexpected error auditing {request.url}: {str(e)}")
        raise HTTPException(status_code=500, detail="An unexpected server error occurred while analyzing the URL.")